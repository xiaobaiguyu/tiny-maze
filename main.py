from os import scandir
e = next(scandir("/input"))
o = open("/output/" + e.name[:-2] + "out", "w")
for b in open(e.path).read().split(" ")[1:]:
    c = int(b.split()[0]) + 1
    d = [x not in ".SE" for x in b] + [1] * c
    q = [b.index("E")]
    for p in q:
        for n in p - 1, p + 1, p - c, p + c:
            if not d[n]:
                d[n] = d[p] + 1
                q += [n]
    print(d[b.index("S")] or -1, file=o)
