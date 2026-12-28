"""belt_version.py PUB.pkl : distances inside a comment box and from box to box, by engine version, against BELT's strand 8"""
import sys, re, pickle, collections
q = pickle.load(open(sys.argv[1], "rb")); X = rb"CommentBlock_ListTitle|EdGraphNode_Comment|GraphEditor.Comment_16x|(?<![0-9A-F])[0-9A-F]{32}(?![0-9A-F])"; D = collections.defaultdict(collections.Counter)
for p in q:
    s = p[1]; t = [(m.start(), m.group()) for m in re.finditer(X, s)]
    for i in range(len(t) - 3):
        if t[i][1] == b"CommentBlock_ListTitle" and t[i + 1][1] == b"EdGraphNode_Comment" and len(t[i + 2][1]) == 32 and t[i + 3][1] == b"GraphEditor.Comment_16x":
            n = [x for x in t[i + 4:i + 5] if x[1] == b"CommentBlock_ListTitle"]; D[p[0]][(t[i + 1][0] - t[i][0], t[i + 2][0] - t[i + 1][0], t[i + 3][0] - t[i + 2][0])] += 1
            if n: D["next", p[0]][n[0][0] - t[i + 3][0]] += 1
print("BELT strand 8: title to class 120, 120; class to number 103, 103; number to picture 214, 214, 214; picture to the next title 382, 375")
for k, v in sorted(D.items(), key=str): print(k, "boxes", sum(v.values()), v.most_common(4), "" if isinstance(k, int) else "| 375 to 382: %d" % sum(c for a, c in v.items() if 374 <= a <= 383))
