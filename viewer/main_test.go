package main

import (
	"errors"
	"io"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"strings"
	"testing"
	"time"
)

// one makes a site with a single text file, listed under the tag "first".
func one(t *testing.T, body string) (*site, string) {
	path := filepath.Join(t.TempDir(), "a.txt")
	if err := os.WriteFile(path, []byte(body), 0o644); err != nil {
		t.Fatal(err)
	}
	s := &site{ready: make(chan struct{})}
	s.list.Store(&listing{table{"/a.txt": {URL: "/a.txt", Path: path, Mime: "text/plain", Tag: "first"}}, time.Now().Add(time.Second)})
	close(s.ready)
	return s, path
}

func get(s *site, url string, header ...string) *httptest.ResponseRecorder {
	r := httptest.NewRequest("GET", url, nil)
	for i := 0; i < len(header); i += 2 {
		r.Header.Set(header[i], header[i+1])
	}
	w := httptest.NewRecorder()
	s.ServeHTTP(w, r)
	return w
}

func TestUnchangedFileIsNotSentAgain(t *testing.T) {
	for _, coding := range []string{"gzip", "identity"} {
		s, _ := one(t, strings.Repeat("old ", 1000))
		first := get(s, "/a.txt?v=first", "Accept-Encoding", coding)
		if !strings.Contains(first.Header().Get("Cache-Control"), "immutable") {
			t.Error(coding, "an address with the present tag is not cached for good")
		}
		if w := get(s, "/a.txt", "Accept-Encoding", coding, "If-None-Match", first.Header().Get("ETag")); w.Code != http.StatusNotModified {
			t.Error(coding, "status", w.Code)
		}
	}
}

func TestFileEditedAfterTheBuild(t *testing.T) {
	for _, coding := range []string{"gzip", "identity"} {
		s, path := one(t, strings.Repeat("old ", 1000))
		old := get(s, "/a.txt", "Accept-Encoding", coding).Header().Get("ETag")
		os.WriteFile(path, []byte(strings.Repeat("new ", 1000)), 0o644)
		later := time.Now().Add(time.Minute)
		os.Chtimes(path, later, later)
		w := get(s, "/a.txt?v=first", "Accept-Encoding", coding, "If-None-Match", old)
		if w.Code != http.StatusOK || w.Header().Get("Cache-Control") != "no-cache" {
			t.Error(coding, "status", w.Code, "Cache-Control", w.Header().Get("Cache-Control"))
		}
	}
}

func TestPathsNeverReachTheFiles(t *testing.T) {
	s, _ := one(t, "text")
	for _, url := range []string{"/../main.go", "/%2e%2e/main.go", "/a.txt/", "//a.txt"} {
		if w := get(s, url); w.Code != http.StatusNotFound {
			t.Error(url, "status", w.Code)
		}
	}
}

func TestFavicon(t *testing.T) {
	s, path := one(t, "icon")
	if w := get(s, "/favicon.ico"); w.Code != http.StatusNotFound {
		t.Error("without an icon: status", w.Code)
	}
	s.list.Load().files["/wiki/assets/icon-32.png"] = &file{Path: path, Mime: "image/png", Tag: "first"}
	if w := get(s, "/favicon.ico"); w.Code != http.StatusOK || w.Header().Get("Content-Type") != "image/png" || w.Body.String() != "icon" {
		t.Error("status", w.Code, w.Header().Get("Content-Type"))
	}
}

type broken struct{ blocks int }

func (b *broken) Read(p []byte) (int, error) {
	if b.blocks--; b.blocks < 0 {
		return 0, errors.New("the disk is gone")
	}
	return len(p), nil
}

func TestHalfAFileIsAnError(t *testing.T) {
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) { sendZipped(w, "broken", &broken{40}) }))
	defer srv.Close()
	r, err := http.Get(srv.URL)
	if err == nil {
		_, err = io.ReadAll(r.Body)
	}
	if err == nil {
		t.Error("the browser takes half a file for a whole one")
	}
}
