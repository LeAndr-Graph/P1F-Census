"""Build a K20 uniform 1-factorisation from a 1-quotient starter over Z_19 (Dinitz, Dukes, Stinson,
Electron. J. Combin. 12 (2005) #R1): S = {inf,0} + {x, a*x : x a nonzero square mod 19};
row i = S + i.

    u1f_k20_416_build.py A OUT       a = 14 or 15: type 4.16;  a = 8 or 12: type 4.6.10

Checks all 171 pairs of rows directly (one cycle type), prints the starter and the cycles of rows 0
and 1, relabels rows 0 and 1 to the standard pair of knu1f, and writes the 19 rows and an 11-row
starter file in knu1f's class format (CRLF); `knu1f 20 TYPE continue 4 OUT_11rows.txt` then gives
the class in canonical form with |Aut|."""
import itertools, sys

q, a, out = 19, int(sys.argv[1]), sys.argv[2]
INF = q
squares = sorted({x * x % q for x in range(1, q)})
row0 = {INF: 0, 0: INF}
for x in squares:
    y = a * x % q
    row0[x] = y; row0[y] = x
assert len(row0) == q + 1, "a must be a nonsquare"
shift = lambda v, i: v if v == INF else (v + i) % q
rows = [{shift(v, i): shift(w, i) for v, w in row0.items()} for i in range(q)]

edges = {(min(v, w), max(v, w)) for r in rows for v, w in r.items()}
assert len(edges) == 190, "not a 1-factorisation"

def cycles(r, s):
    seen, cyc = set(), []
    for st in [INF] + sorted(r):
        if st in seen: continue
        c, x = [], st
        while True:
            c.append(x); seen.add(x); x = r[x]
            c.append(x); seen.add(x); x = s[x]
            if x == st: break
        cyc.append(c)
    return cyc

types = {}
for i, j in itertools.combinations(range(q), 2):
    t = tuple(sorted(len(c) for c in cycles(rows[i], rows[j])))
    types[t] = types.get(t, 0) + 1
print("a = %d: pairs of rows by cycle type: %s" % (a, types))
assert len(types) == 1 and sum(types.values()) == 171, "not uniform"
typ = ".".join(map(str, list(types)[0]))

name = lambda v: "inf" if v == INF else str(v)
print("starter:", " ".join("{%s,%s}" % (name(v), name(w)) for v, w in sorted(row0.items()) if v < w or w == INF and v == 0))
for c in sorted(cycles(rows[0], rows[1]), key=len):
    print("rows 0 and 1, %d-cycle: (%s)" % (len(c), ", ".join(name(v) for v in c)))

# relabel: (row 0, row 1) -> standard pair, cycles in order of length
cyc = sorted(cycles(rows[0], rows[1]), key=len)
sigma, v = {}, 0
for c in cyc:
    for k, x in enumerate(c): sigma[x] = v + k
    v += len(c)
std = [sorted((min(sigma[x], sigma[y]), max(sigma[x], sigma[y])) for x, y in r.items() if x < y) for r in rows]
std = [std[0], std[1]] + sorted(std[2:])
def write(fname, rs):
    with open(fname, "w", newline="") as f:
        f.write("=== type %s: 1 class(es) with %d rows\r\n#1 |Aut| = 1\r\n" % (typ, len(rs)))
        for r in rs:
            f.write("".join("%3d%3d" % e for e in r) + "\r\n")
write(out + "_19rows.txt", std)
write(out + "_11rows.txt", std[:11])
print("type %s; written %s_19rows.txt and %s_11rows.txt" % (typ, out, out))
