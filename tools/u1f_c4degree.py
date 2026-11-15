"""c4-degree statistics of U1F partials (.part files written by knu1f with U1F_SMALLKEEP).

For a partial with rows R_0..R_{k-1} (every two form a type with one 4-cycle, e.g. 4.16), the c4
degree of (vertex v, row R) is the number of other rows X with v on the 4-cycle of R u X. The
search maps every triple (R, X, v on the 4-cycle of R u X) to the standard pair (R1, R2) with v -> 0,
so a partial is generated once per unit of c4 degree. A canonicity rule "0 and R1 have the largest
c4 degree" keeps only the triples with (v, R) at the maximum.

Prints, over all classes: total triples, triples kept by the rule, the reduction factor, and the
distribution of the maximum degree and of the number of (v, R) attaining it.

Usage: python u1f_c4degree.py N file.part [file2.part ...]
"""
import sys
from collections import Counter


def four_cycle(a, b, n):
    """Vertices of the 4-cycle of the union of matchings a and b (None if there is none)."""
    seen = [False] * n
    for s in range(n):
        if seen[s]:
            continue
        cyc, v, use_a = [], s, True
        while True:
            seen[v] = True
            cyc.append(v)
            v = a[v] if use_a else b[v]
            use_a = not use_a
            if v == s and use_a:
                break
        if len(cyc) == 4:
            return cyc
    return None


def main():
    n = int(sys.argv[1])
    total = kept = classes = 0
    max_dist, ties_dist = Counter(), Counter()
    for path in sys.argv[2:]:
        with open(path) as f:
            for line in f:
                x = list(map(int, line.split()))
                if len(x) < 1 + 2 * n or (len(x) - 1) % n:
                    continue
                rows = [x[1 + i * n:1 + (i + 1) * n] for i in range(len(x) // n)]
                k = len(rows)
                deg = [[0] * k for _ in range(n)]
                for r in range(k):
                    for s in range(r + 1, k):
                        c = four_cycle(rows[r], rows[s], n)
                        for v in c:
                            deg[v][r] += 1
                            deg[v][s] += 1
                flat = [d for dv in deg for d in dv]
                m = max(flat)
                t = sum(flat)
                kp = m * flat.count(m)
                total += t
                kept += kp
                classes += 1
                max_dist[m] += 1
                ties_dist[flat.count(m)] += 1
    print(f"{classes} classes; triples {total}, kept by the max-c4-degree rule {kept}, "
          f"reduction x{total / kept:.2f}")
    print("max degree:", dict(sorted(max_dist.items())))
    print("(v, R) at the max:", dict(sorted(ties_dist.items())))


if __name__ == "__main__":
    main()
