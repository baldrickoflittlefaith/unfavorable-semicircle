"""Shows that the first post on the Google+ page is made of pieces of the code of two web pages.
Written to be read.

    python3 page_code.py first-post.txt twitter.html video.html googleplus.html

first-post.txt is the post as a Reddit user decoded and quoted it on March 14, 2016. The other three are
pages of that time, saved by the Internet Archive: a Twitter profile, that of @unfavorablesemi; the page
of a YouTube video of somebody else; and the Google+ page itself. The box on the wiki has their
addresses.

HOW. Page code consists of TAGS, short commands between < and >. The program takes every tag of the post
of 12 signs or more and looks for the most similar tag of each saved page. SIMILARITY is the share of
signs that both have in the same order; 1 is an equal tag. The post has disturbed signs, so 0.85 counts
as found.

CONTROLS. The saved Google+ page, on which the post itself stands as text and not as code; and the tags
of the post with the letters of each in random order.

EXPECTED. 57 tags. 18 are found on the Twitter profile and 27 on the page of the other video, none
on both. None is found on the Google+ page, and none of the tags in random order anywhere.
The 12 tags found on neither page are printed. One is empty. The others name the video RELOCK
(9pV9mwnaeVA), its channel, its category or a Google+ account, which another video's page lacks.
Needs Python 3 only.
"""
import difflib
import html
import random
import re
import sys

FOUND = 0.85


def tidy(text):
    text = html.unescape(text)
    for sign in "\u201d\u201c\uff02":                             # curved quotation marks
        text = text.replace(sign, '"')
    return re.sub(r"\s+", " ", text).strip()


def similarity(one, other):
    pairs = difflib.SequenceMatcher(None, one, other, False).get_matching_blocks()
    return sum(pair.size for pair in pairs) / max(len(one), len(other))


def found_on(page, tags):
    """The numbers of the tags that have a similar one on the page."""
    page = re.sub(r"(?s)<script.*?</script>", "", page)
    there = {tidy(tag) for tag in re.findall(r"<[^<>]{8,600}>", page)}
    return {k for k, tag in enumerate(tags)
            if any(similarity(tag, other) >= FOUND for other in there
                   if abs(len(tag) - len(other)) <= 0.18 * max(len(tag), len(other)))}


def main(post, *pages):
    with open(post, encoding="utf-8") as file:
        tags = [tag for tag in re.findall(r"<[^<>]{10,}>", tidy(file.read())) if len(tag) >= 12]
    random.seed(0)
    mixed = ["<" + "".join(random.sample(tag[1:-1], len(tag) - 2)) + ">" for tag in tags]
    print(f"{len(tags)} tags of 12 signs or more in the post")
    found = []
    for name in pages:
        with open(name, encoding="utf-8", errors="replace") as file:
            page = file.read()
        found.append(found_on(page, tags))
        print(f"   {len(found[-1]):2} are on {name}. CONTROL, letters in random order: "
              f"{len(found_on(page, mixed))}")
    print(f"on both of the first two pages: {len(found[0] & found[1])}; on neither:")
    for k, tag in enumerate(tags):
        if k not in found[0] | found[1]:
            print("  ", tag[:90])


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
