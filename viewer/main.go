// ufsc-viewer serves the Unfavorable Semicircle video page and wiki. By default it listens on
// this machine only; a proxy in front of it can add HTTPS. Start it in the folder viewer/, after rebuild.sh has made routes.json.
package main

import (
	"bytes"
	"compress/gzip"
	"crypto/sha256"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"log"
	"net"
	"net/http"
	"net/url"
	"os"
	"path/filepath"
	"regexp"
	"runtime/debug"
	"strings"
	"sync"
	"sync/atomic"
	"time"
)

type file struct {
	URL  string `json:"url"`
	Path string `json:"path"` // relative to the project root
	Mime string `json:"mime"`
	Tag  string `json:"tag"`
	body []byte // set for the two pages put together here
}

// Every servable file, by address. Request paths never reach the filesystem.
type table map[string]*file

// What the last build listed, and when. A file changed after that is no longer the one its tag was made from.
type listing struct {
	files table
	built time.Time
}

const wikiPolicy = "default-src 'none'; img-src 'self' data:; media-src 'self'; connect-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self'; form-action 'none'; base-uri 'none'; frame-ancestors 'none'"
const playerPolicy = "default-src 'none'; img-src 'self' data:; media-src 'self'; connect-src 'self'; style-src 'unsafe-inline'; script-src 'self' 'unsafe-inline'; base-uri 'none'; frame-ancestors 'none'"

var link = regexp.MustCompile(`(?:src|href)="(/[^"?#]+\.(?:js|json))"`)

// assemble makes a page from viewer/web: its scripts and data get content-hashed addresses, so the browser needn't ask about them again.
func (t table) assemble(url, path string, fill func([]byte) []byte) error {
	html, err := os.ReadFile(path)
	if err != nil {
		return err
	}
	html = link.ReplaceAllFunc(html, func(m []byte) []byte {
		if f := t[string(link.FindSubmatch(m)[1])]; f != nil {
			return fmt.Appendf(m[:len(m)-1:len(m)-1], `?v=%s"`, f.Tag)
		}
		return m
	})
	html = fill(html)
	t[url] = &file{Path: path, Mime: "text/html; charset=utf-8", Tag: fmt.Sprintf("%x", sha256.Sum256(html))[:16], body: html}
	return nil
}

func load(dir string) (*listing, error) {
	routes := filepath.Join(dir, "routes.json")
	info, err := os.Stat(routes)
	if err != nil {
		return nil, err
	}
	list, err := os.ReadFile(routes)
	if err != nil {
		return nil, err
	}
	var files []file
	if err := json.Unmarshal(list, &files); err != nil {
		return nil, err
	}
	t := make(table, len(files))
	for i := range files {
		f := &files[i]
		at, err := url.PathUnescape(f.URL)
		if err != nil {
			return nil, err
		}
		f.Path = filepath.Join(dir, "..", f.Path)
		t[at] = f
	}
	manifest, err := os.ReadFile(filepath.Join(dir, "web", "manifest.json"))
	if err != nil {
		return nil, err
	}
	var safe, small bytes.Buffer
	if err := json.Compact(&small, manifest); err != nil {
		return nil, err
	}
	json.HTMLEscape(&safe, small.Bytes())
	fill := func(html []byte) []byte { return bytes.Replace(html, []byte("__MANIFEST__"), safe.Bytes(), 1) }
	for at, name := range map[string]string{"/viewer": "index.html", "/3d": "3d.html"} {
		if listed := t[at]; listed != nil && filepath.Base(listed.Path) != name { // wiki/text_only.py lists a page that says why the tool is empty
			continue
		}
		if err := t.assemble(at, filepath.Join(dir, "web", name), fill); err != nil {
			return nil, err
		}
	}
	return &listing{t, info.ModTime()}, nil
}

// Compressed copies are kept in memory, made on first use and all dropped when they grow past the limit.
const zippedLimit = 48 << 20

var zipped = struct {
	sync.Mutex
	size int
	by   map[string][]byte
}{by: map[string][]byte{}}

func compresses(f *file) bool {
	switch filepath.Ext(f.Path) {
	case ".rgb", ".dots", ".model", ".sym": // colours, dots and letters, a fifth to two thirds of the size when compressed
		return true
	}
	return strings.HasPrefix(f.Mime, "text/") || strings.HasPrefix(f.Mime, "application/json") || strings.HasPrefix(f.Mime, "image/svg")
}

// spelled finds the page that an unknown address means in other letters: /wiki/LOCK, /wiki/Max_Tend, /wiki/lock/, /LOCK. "" if there is none.
// The rule is that of slug() in wiki/build.py and of wiki/assets/lost.js: small letters and digits, and one hyphen for everything between them. ⊕ is the sign of Stabilitory Newing: ⊕BROTHER is sn-brother.
func (t table) spelled(path string) string {
	m := typed.FindStringSubmatch(path)
	if m == nil {
		return ""
	}
	name := strings.NewReplacer("*", "star", "⊕", "sn-").Replace(strings.ToLower(strings.TrimSuffix(m[2], ".html")))
	name = strings.Trim(between.ReplaceAllString(name, "-"), "-")
	to := "/wiki/" + m[1] + name
	if f := t[to]; name == "" || f == nil || to == path || !strings.HasPrefix(f.Mime, "text/html") {
		return ""
	}
	return to
}

var typed, between = regexp.MustCompile(`^/(?:wiki/)?((?:tag|original)/)?([^/]+)/?$`), regexp.MustCompile(`[^a-z0-9]+`)

type site struct {
	list  atomic.Pointer[listing]
	ready chan struct{} // closed once list is set
}

func (s *site) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	<-s.ready
	if r.Method != "GET" && r.Method != "HEAD" {
		http.Error(w, "method not allowed", http.StatusMethodNotAllowed)
		return
	}
	// The wiki is the front page. Its script sends addresses such as /#one-offs/lock, from the time when the player was here, on to the player.
	switch r.URL.Path {
	case "/", "/wiki":
		to := "/wiki/"
		if r.URL.RawQuery != "" { // the words of a search
			to += "?" + r.URL.RawQuery
		}
		http.Redirect(w, r, to, http.StatusFound)
		return
	case "/viewer/", "/3d/":
		http.Redirect(w, r, strings.TrimSuffix(r.URL.Path, "/"), http.StatusFound)
		return
	}
	list := s.list.Load()
	f := list.files[r.URL.Path]
	if f == nil && r.URL.Path == "/favicon.ico" { // browsers ask for it where a page names no icon
		f = list.files["/wiki/assets/icon-32.png"]
	}
	if f == nil {
		if to := list.files.spelled(r.URL.Path); to != "" {
			if r.URL.RawQuery != "" {
				to += "?" + r.URL.RawQuery
			}
			http.Redirect(w, r, to, http.StatusFound)
			return
		}
		// Someone who follows a wrong link gets a page with a way on; a program gets the plain line.
		if page := list.files["/wiki/not-found"]; page != nil && strings.Contains(r.Header.Get("Accept"), "text/html") {
			if body, err := os.ReadFile(page.Path); err == nil {
				w.Header().Set("Content-Type", page.Mime)
				w.Header().Set("Content-Security-Policy", wikiPolicy)
				w.Header().Set("X-Content-Type-Options", "nosniff")
				w.WriteHeader(http.StatusNotFound)
				w.Write(body)
				return
			}
		}
		http.NotFound(w, r)
		return
	}
	h := w.Header()
	h.Set("X-Content-Type-Options", "nosniff")
	var body io.ReadSeeker = bytes.NewReader(f.body)
	key, tag := f.Path+f.Tag, f.Tag
	size := int64(len(f.body))
	if f.body == nil {
		file, err := os.Open(f.Path)
		if err != nil {
			log.Print(err)
			http.Error(w, "file unavailable", http.StatusNotFound)
			return
		}
		defer file.Close()
		if info, err := file.Stat(); err == nil {
			size = info.Size()
			key = fmt.Sprint(f.Path, size, info.ModTime())
			if info.ModTime().After(list.built) { // edited since the build: a browser that holds the listed version must get this one
				tag = fmt.Sprintf("%s-%x", f.Tag, info.ModTime().UnixNano())
			}
		}
		body = file
	}
	h.Set("Content-Type", f.Mime)
	if r.URL.Path == "/viewer" { // a page of our own with its script inside
		h.Set("Content-Security-Policy", playerPolicy)
	} else if strings.HasPrefix(f.Mime, "text/html") || strings.HasPrefix(f.Mime, "image/svg") {
		// Wiki pages include saved copies of other people's text: only our own script may run.
		h.Set("Content-Security-Policy", wikiPolicy)
	}
	// Links carry the tag, a fingerprint of the content, so an address with the present tag can be cached for good.
	if r.URL.Query().Get("v") == tag {
		h.Set("Cache-Control", "private, max-age=31536000, immutable")
	} else {
		h.Set("Cache-Control", "no-cache")
	}
	h.Set("ETag", `"`+tag+`"`)
	if size > 1000 && compresses(f) {
		h.Set("Vary", "Accept-Encoding")
		if r.Method == "GET" && r.Header.Get("Range") == "" && strings.Contains(r.Header.Get("Accept-Encoding"), "gzip") {
			h.Set("ETag", `W/"`+tag+`"`)
			if strings.Contains(r.Header.Get("If-None-Match"), `"`+tag+`"`) {
				w.WriteHeader(http.StatusNotModified)
				return
			}
			h.Set("Content-Encoding", "gzip")
			sendZipped(w, key, body)
			return
		}
	}
	// ServeContent handles byte ranges, If-Range, 304s and HEAD, and copies
	// from the file with sendfile, so nothing is buffered here.
	http.ServeContent(w, r, "", time.Time{}, body)
}

// sendZipped sends the kept copy, or compresses while sending and keeps the result.
func sendZipped(w http.ResponseWriter, key string, body io.Reader) {
	zipped.Lock()
	kept := zipped.by[key]
	zipped.Unlock()
	if kept != nil {
		w.Header().Set("Content-Length", fmt.Sprint(len(kept)))
		w.Write(kept)
		return
	}
	var out bytes.Buffer
	z, _ := gzip.NewWriterLevel(io.MultiWriter(w, &out), 7) // 6 leaves dots a fifth larger, 9 takes eight times as long
	if _, err := io.Copy(z, body); err != nil || z.Close() != nil {
		panic(http.ErrAbortHandler) // the reader left, or the file can't be read: end the connection, or half a file would pass for a whole one
	}
	zipped.Lock()
	defer zipped.Unlock()
	if zipped.by[key] != nil {
		return // another request made the same copy meanwhile
	}
	if zipped.size += out.Len(); zipped.size > zippedLimit {
		clear(zipped.by)
		zipped.size = out.Len()
	}
	zipped.by[key] = out.Bytes()
}

// follow loads the list of files, and again whenever a build has changed it, so a new build needs no restart.
func (s *site) follow(dir string) {
	var last, failed string
	for ; ; time.Sleep(500 * time.Millisecond) {
		now := ""
		for _, name := range []string{"routes.json", "web/manifest.json", "web/index.html", "web/3d.html"} {
			if info, err := os.Stat(filepath.Join(dir, name)); err == nil {
				now += fmt.Sprint(info.Size(), info.ModTime())
			}
		}
		if now == last {
			continue
		}
		list, err := load(dir)
		if err != nil {
			if s.list.Load() == nil {
				log.Fatal(err)
			}
			if now != failed { // half-written, perhaps: look again shortly, but say it once
				log.Print("keeping the old list: ", err)
			}
			failed = now
			continue
		}
		last = now
		if s.list.Swap(list) == nil {
			close(s.ready)
		}
		log.Print(len(list.files), " files")
	}
}

func main() {
	addr := flag.String("addr", "127.0.0.1:8793", "listen address")
	dir := flag.String("dir", ".", "viewer directory")
	flag.Parse()
	debug.SetMemoryLimit(160 << 20) // the service is stopped at 256 MB, and a new list is read while the old one is in use

	// Listen first: whoever comes while the list is being read waits a moment and is not turned away.
	l, err := net.Listen("tcp", *addr)
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("http://%s", *addr)
	s := &site{ready: make(chan struct{})}
	go s.follow(*dir)
	// No WriteTimeout: a paused video legitimately holds its response open.
	srv := &http.Server{Handler: s, ReadHeaderTimeout: 5 * time.Second, IdleTimeout: 2 * time.Minute}
	if err := srv.Serve(l); !errors.Is(err, http.ErrServerClosed) {
		log.Fatal(err)
	}
}
