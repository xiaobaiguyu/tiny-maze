from os import scandir

e = next(scandir("/input"))
o = open("/output/" + e.name[:-2] + "out", "w")
for b in open(e.path).read().split(" ")[1:]:
    c = int(b.split("\n")[0]) + 1
    g = b.replace("\n", "#") + "#" * c
    d = [x == "#" for x in g]
    q = [g.index("E")]
    for p in q:
        for n in (p - 1, p + 1, p - c, p + c):
            if d[n] < 1:
                d[n] = d[p] + 1
                q.append(n)
    print(d[g.find("S")] or -1, file=o)
