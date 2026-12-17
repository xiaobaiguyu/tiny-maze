import os

f = os.listdir("/input")[0]
o = open("/output/" + f[:-3] + ".out", "w")
for b in open("/input/" + f).read().split(" ")[1:]:
    c = int(b.split()[0]) + 1
    d = [-1 if x in ".SE" else 0 for x in b] + [0] * c
    q = [b.index("E")]
    d[q[0]] = 0
    for p in q:
        for n in (p - 1, p + 1, p - c, p + c):
            if d[n] < 0:
                d[n] = d[p] + 1
                q.append(n)
    print(d[b.index("S")], file=o)
