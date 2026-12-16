from os import scandir

e = next(scandir("/input"))
a = []
for b in open(e.path).read().split(" ")[1:]:
    c = int(b.split("\n")[0])
    g = b.replace("\n", "#") + "#" * (c + 1)
    d = [-1] * len(g)
    q = [g.find("E")]
    d[q[0]] = 0
    for p in q:
        for n in (p - 1, p + 1, p - c - 1, p + c + 1):
            if g[n] != "#" and d[n] == -1:
                d[n] = d[p] + 1
                q.append(n)
    a.append(str(d[g.find("S")]))
open("/output/" + e.name[:-2] + "out", "w").write("\n".join(a))
