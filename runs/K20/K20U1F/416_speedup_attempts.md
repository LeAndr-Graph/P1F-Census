# K20 U1F 4.16: speed-up attempts, 2026-11-24

Search: `knu1f 20 4.16 max 8 12 F E`, the head settings (U1F_CANONFILTER, U1F_LAZYROWS,
U1F_CANONPAIRS="50 2500", SMALLROWS/SMALLKEEP, TEAM), knu1f at Census ccad577, user's laptop
(i7 Alder Lake, 16 GB), 8 threads, BELOW NORMAL. All code changes were tested and then reverted;
`tools/knu1f.cpp` is unchanged.

Test jobs:
- **4734** (late head, small): a full job, ~135 s; result file md5 `b8437b6b` in every run.
- **187** (head, where Andrei's PC is now, ~3,000 s on 26 threads there): capped by U1F_MAXSEC,
  compared by the first-row branches handed out at 600 s (setup = matrix build, ~5 min, the same
  in all runs).

## Profile (VTune hotspots, job 187)

- Default settings: setup (matrix build) about half of a 10-min profile, but ~3% of a full job.
  In the search, `buildRow` (local rows gathered from the mid matrix) is ~60% of the time,
  `dfs` ~13%: memory-bound (mid matrix up to 32k rows x 512 words = 128 MB per thread).
- With U1F_LOCAL=32768: `buildRow` drops to 274 s, `dfs` AND loop (knu1f.cpp:1021-1022) is
  ~3,000 of ~6,500 CPU s.

## Results

| Attempt | Job 4734 (s) | Job 187 | Verdict |
|---|---|---|---|
| control (U1F_LOCAL=4096) | 134-144 | 2.34 branches/s | |
| branchless `buildRow` (no `if` for the 2nd word) | 136 vs 137-153 | - | ~1%, reverted |
| `buildRow` skip zero words | 244 | - | 1.8x slower |
| U1F_MID=8192 | 387 | - | much slower |
| U1F_MID=16384 or U1F_LOCAL=2048 | 131-132 | - | no change |
| U1F_LOCAL=8192 | 124-127 | - | ~7% |
| U1F_LOCAL=12288 / 16384 | 97-103 / 96-98 | 16k: 2.29 branches/s | 1.4x on 4734, nothing on 187 |
| **U1F_LOCAL=32768** (mid never used) | 97-103 | **2.67 branches/s** | **~1.14x on 187 (1 run)** |
| U1F_LOCAL=65536 | - | killed: laptop free RAM 641 MB | needs more RAM |
| orbit-owner cut in dfs on triples of chosen rows (U1F_ORBITDFS) | 204 (all depths), ~240 (depths 2-3) vs 133 | - | slower: ~100 lookups per candidate, few cuts |
| lazy mid matrix (rows built on first read, U1F_LAZYMID) | 154 vs 133-144 | - | slower: rows gathered twice |
| fail-fast AND order (smallest row groups first), at LOCAL=32k | 103 vs 97-103 | 573 vs 817 branches at 600 s | ~30% slower |
| aligned AVX2 whole-row AND (/DU1F_ALIGNED_AND=1), at LOCAL=32k | 112 vs 97-103 | 522 vs 817 branches at 600 s | ~36% slower |
| K=11 instead of 12 (LOCAL=4096) | - | 2.43 vs 2.56 branches/s; 21,112 classes after 817 of 21,189 branches (~550k per job, continue ~2,600 s) | worse for head jobs |

Correctness checks: every code variant gave identical "max" class files on K12 4.8, K14 4.10,
K14 6.8, K14 4.4.6 and K16 4.4.4.4 (with tiny U1F_MID / U1F_LOCAL where the mid/local matrices
mattered), and the same job 4734 result file.

## Information from the dropped groups (2026-11-25)

SMALLROWS keeps the 9 smallest of the 16 free row groups. Diagnostic count (U1F_DROPSTAT, no
search, reverted) on jobs 187-191, 1000-1002, 4734: of 98k-236k kept candidates per job, 0 have no
compatible candidate in some dropped group (14k-30k candidates each); of 2,000 sampled compatible
pairs per job, 0 lack a common compatible candidate in some dropped group. One or two rows never
empty a dropped group, so the dropped groups give no cheap prune.

Merging the continue pass into the K-row pass would save nothing: continue takes 1-4 s per chunk
of 25 jobs (~75,000 s) on Andrei's PC.

## Memory-access profile and row-copy statistics (2026-11-25)

VTune memory-access (sampling driver, run as administrator; ⚠ crashed/hung the laptop twice when
OptiKey/Tobii and the watchdog were running), job 187, search phase only (400-700 s): DRAM bandwidth
saturated 99.6% of the time (26.2 GB/s average, measured platform peak 25 GB/s); buildRow + pext ~75%
of CPU time. Diagnostic U1F_ROWSTAT (reverted), job 4734: a row copy into mid reads 175 of 192 source
lines, into local 17 of 17, and keeps only 8-10% of the bits read. Cache lines are fully used, so a
new line layout cannot help; the waste is the ~11x thinning per compaction, intrinsic to compacting.

## Half-row gather with in-cache mirror (2026-11-25, reverted)

U1F_HALFROWS: the local matrix built at once, each row only from its own word to the end (symmetric
matrix), the lower part mirrored by 64 x 64 tile transposes. Identical class files (K12-K16) and
job 4734 result. Job 4734 (4 threads): 356 s vs 201 s. Job 187 (8 threads): 2.03 branches/s vs 2.56
(setup 370 vs 321 s in that run, so ~10% slower after allowing for it). Conclusion: lazy rows build far
fewer rows than "all", so eager half rows lose; the traffic model "every local row is built" was wrong.

## Conclusions

- The search is limited by memory reads of matrix rows, not by arithmetic: branch removal, AVX2
  and check reordering do not help, and extra cache-unfriendly work hurts.
- The only gain: **U1F_LOCAL=32768** (no mid matrix; a lazy local matrix gathered straight from
  the job's matrix), ~1.14x on head job 187 from one 15-min run. Cost: up to 128 MB per thread
  (~3.3 GB more on Andrei's PC at 26 threads). Not deployed.
- Thread count: 32 threads on Andrei's i9-14900K (24 cores) gave no gain over 26 (estimate2).
- K=11 helps only late head jobs (jobs 4725-5000 on the laptop: ~1.5x); K=12 stays for the head.
- Untried: large pages (needs the Windows right "Lock pages in memory"); reordering candidates
  so that live ones share words.
