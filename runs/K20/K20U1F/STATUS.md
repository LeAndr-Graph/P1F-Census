# K20 uniform 1-factorisations (U1F): status

All results below were computed with the Census program `tools/knu1f.cpp` (exe `knu1f.exe`; env options in
`tools/knu1f_README.md`). They were not computed with the symmetry-based tools in the Graph-Symmetry/U1F repo.
Searches are FULL (no 4-cycle-first subset). Results are classes up to isomorphism.

Updated 2026-12-05.

**Final result: all 11 non-Hamiltonian types are done. K20 has exactly two non-perfect uniform
1-factorisations up to isomorphism, of types 4.6.10 and 4.16, both with |Aut| = 171.**

## Results by type (11 non-Hamiltonian cycle types)

| type | classes | state | files |
|---|---|---|---|
| 4.6.10 | 1, \|Aut\| 171 | done | AllResults/K20_U1F_4.6.10.txt |
| 4.16 | 1, \|Aut\| 171 | done 2026-12-05 | AllResults/K20_U1F_4.16.txt |
| 8.12 | 0 | done 2026-11-14 | K20U1F_8.12_k11_chunks.log, K20U1F_8.12_k11_summary.txt |
| 6.14 | 0 | done 2026-11-16 | K20U1F_6.14_k10_chunks.log, K20U1F_6.14_k10_summary.txt |
| 4.4.4.4.4, 4.4.4.8, 4.4.6.6, 4.4.12, 4.8.8, 6.6.8, 10.10 | 0 each | done | K20U1F_full.log, K20U1F_six.log |

Both known classes (4.6.10 and 4.16) belong to the 1-quotient / square-starter family
(Z19 starter {x, 14x}; Dinitz-Dukes-Stinson 2005).

## 4.16: orbit jobs 0-45468

| jobs | where | settings | state | files |
|---|---|---|---|---|
| 0-2000 | Andrei PC, 26 thr | K=12, run26_fast2.bat, then run26_fast3.bat (LAST=2000, pair rule 50-3000, PAIRMINBR=1500, exe md5 911b8840) | done 2026-12-05 13:30, 0 U1F (80 chunks; started 2026-11-16) | share `remote_u1f_4.16_head` (local copy C:\TripleSys\SharedWithLeonid), logs K20U1F_4.16full_k12_head.log, _2.log, _3.log |
| 2000-2900 | laptop, 8 thr | K=11, pair rule, PAIRMINBR=1500 (exe 911b8840) | done 2026-12-03, 0 U1F (760 jobs searched, 38.1 h) | remote_u1f_4.16_head_2000 |
| 2900-3000 | laptop, 8 thr | K=12, pair rule, PAIRMINBR=1500 (exe 911b8840) | done 2026-12-01, 0 U1F | test_2900_3100 |
| 3000-4000 | laptop, 8 thr | 3000-3524 K=12; 3525-3999 K=10 + pair rule | done 2026-11-30, 0 U1F | remote_u1f_4.16_head_3000 |
| 4000-4500 | laptop, 8 thr | K=11 | done 2026-11-26, 0 U1F | remote_u1f_4.16_head_4000 |
| 4500-5000 | laptop, 8 thr | 4500-4724 K=12, 4725-4999 K=11 | done 2026-11-24, 0 U1F | remote_u1f_4.16_head_4500 |
| 5000-45468 | Andrei PC, 26 thr | K=12 | done 2026-11-16: 1 class (chunk 16000-16200, owner job 16149), identical to AllResults | remote_u1f_4.16_tail |

Each chunk leaves `K20_U1F_continued_4.16_full_k1*_F-E.txt`, and its first line gives the 19-row count.

**Final check, 2026-12-05:** all chunk files of the folders above together (411 files; the 4 files of
2900-3000 and 2 of 3000-3050 exist twice) cover orbit jobs 0-45468 with no gap. Every file has
0 classes except chunk 16000-16200 of the tail: 1 class, byte-identical (md5 3e6119ba...) to
AllResults/K20_U1F_4.16.txt. Result: **4.16 has exactly 1 class**, the 1-quotient starter class
(Z19, {x, 14x}), |Aut| 171.

Exe check (2026-11-30): with the newest exe (911b8840), job 16149 finds exactly the known class,
byte-identical to AllResults, both with the pair rule forced on and with PAIRMINBR=1500
(folder test_pairminbr).

Older 4.16 runs restricted to vertex 0 on a 4-cycle with row 1 (U1F_CYCLE4FIRST: remote_4.16, backup_k11_*,
backup_k12_*, *_4.16c4_*) cover only a SUBSET of candidates. They do not count toward the full result.

Speed-up history: 416_speedup_attempts.md.
