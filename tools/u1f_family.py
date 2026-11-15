"""Uniform 1-factorisations of K_{q+1}, q prime, q = 3 mod 4, from starters fixed by the squares.

Vertices Z_q and inf. For a nonsquare a (a != 1): starter S_a = {inf,0} + {x, a*x : x a nonzero
square}; row i = S_a + i. The maps x -> s*x + b (s a square) are automorphisms, they act on the rows
as on Z_q, and because -1 is a nonsquare they are transitive on unordered pairs of rows. So every
pair of rows has the same cycle type: the factorisation is uniform, of the type of row 0 + row 1.
The script checks uniformity directly (all pairs with row 0) and prints the type for every a."""
import sys

def run(q):
    squares = sorted({x * x % q for x in range(1, q)})
    nons = [a for a in range(2, q) if a not in squares]
    INF = q
    out = {}
    for a in nons:
        row0 = {INF: 0, 0: INF}
        for x in squares:
            y = a * x % q
            row0[x] = y; row0[y] = x
        assert len(row0) == q + 1
        def row(i):
            r = {}
            for v, w in row0.items():
                v2 = v if v == INF else (v + i) % q
                w2 = w if w == INF else (w + i) % q
                r[v2] = w2
            return r
        rows = [row(i) for i in range(q)]
        # a 1-factorisation: every edge once
        edges = set()
        for r in rows:
            for v, w in r.items():
                if v < w: edges.add((v, w))
        assert len(edges) == (q + 1) * q // 2, "not a 1-factorisation"
        def ctype(r, s):
            seen, lens = set(), []
            for st in r:
                if st in seen: continue
                n, x = 0, st
                while True:
                    seen.add(x); x = r[x]; seen.add(x); x = s[x]; n += 2
                    if x == st: break
                lens.append(n)
            return tuple(sorted(lens))
        types = {ctype(rows[0], rows[i]) for i in range(1, q)}
        assert len(types) == 1, "not uniform"
        t = types.pop()
        out.setdefault(".".join(map(str, t)), []).append(a)
    return out

for q in [int(s) for s in sys.argv[1:]]:
    res = run(q)
    print("K%d (q = %d):" % (q + 1, q))
    for t, al in sorted(res.items(), key=lambda kv: (len(kv[0]), kv[0])):
        tag = "perfect" if t == str(q + 1) else "NOT perfect"
        print("   type %-28s %-11s a = %s" % (t, tag, " ".join(map(str, al))))
