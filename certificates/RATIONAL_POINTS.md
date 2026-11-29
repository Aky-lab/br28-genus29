# All 24 rational projective points on BR28

Combining the final four-cover theorem with the exceptional fibres gives the following explicit rational locus. Coordinates are primitive integers in the upstream z₀,…,z₇ ordering, with first nonzero coordinate positive. The distinct-value count uses the original 25-cell linear map.

| Label | f | Projective coordinates | Distinct cell values |
|---|---|---|---:|
| P1 | ∞ | 1 1 1 -1 -1 -1 0 1 | 3 |
| P2 | ∞ | 1 -1 -1 -1 1 -1 0 -1 | 3 |
| P3 | ∞ | 1 1 1 0 0 -1 1 1 | 3 |
| P4 | ∞ | 1 1 -1 0 0 1 1 -1 | 3 |
| P5 | ∞ | 1 1 1 0 0 1 -1 -1 | 3 |
| P6 | ∞ | 1 -1 -1 0 0 1 1 1 | 3 |
| P7 | ∞ | 1 1 1 -1 1 1 0 -1 | 3 |
| P8 | ∞ | 1 1 -1 1 1 -1 0 1 | 3 |
| R1 | −2 | 0 1 1 0 0 0 -1 0 | 3 |
| R2 | 0 | 1 -1 -1 -1 0 -1 1 1 | 3 |
| R3 | −2 | 1 1 0 0 1 0 0 -1 | 3 |
| R4 | −2 | 0 1 1 0 -1 0 0 0 | 3 |
| R5 | 0 | 1 1 -1 0 1 1 0 -1 | 3 |
| R6 | 0 | 1 1 1 -1 0 1 1 -1 | 3 |
| R7 | 0 | 1 1 1 0 1 -1 0 1 | 3 |
| R8 | −2 | 0 0 1 0 0 1 0 0 | 3 |
| R9 | 0 | 1 1 1 0 -1 1 0 1 | 3 |
| R10 | −2 | 1 1 0 0 0 0 1 1 | 3 |
| R11 | 0 | 1 1 -1 1 0 -1 1 1 | 3 |
| R12 | −2 | 1 0 0 0 0 -1 0 1 | 3 |
| R13 | −2 | 0 0 1 -1 0 -1 0 0 | 3 |
| R14 | 0 | 1 1 1 -1 0 -1 -1 -1 | 3 |
| R15 | −2 | 1 0 0 -1 0 1 0 -1 | 3 |
| R16 | 0 | 1 -1 -1 0 1 1 0 -1 | 3 |

## Completeness and reconstruction

1. Every rational point must lie above 0, −2, −1 or infinity by the [four-cover theorem](https://github.com/Aky-lab/ppl151-bimagic/blob/4106ece131bcbc10d4473ef17c2033fcd4c69ddf/br28_cover113_global_elimination_referee.md).
2. The degree of f=F₀/Q₃₃ on BR28 is 16 after removing its common divisor. At the eight P points the orders of F₀ and Q₃₃ are 1 and 3; at eight R points they are 3 and 1. These give eight distinct double poles and eight distinct double zeros. Each list exhausts its degree-16 fibre. [Shared-divisor calculation](https://github.com/Aky-lab/ppl151-bimagic/blob/4106ece131bcbc10d4473ef17c2033fcd4c69ddf/data/centrosymmetric_br28_pencil_shared_divisor.json) · [F₀ multiplicities](https://github.com/Aky-lab/ppl151-bimagic/blob/4106ece131bcbc10d4473ef17c2033fcd4c69ddf/data/centrosymmetric_br28_f0_generic_linear_qq_analysis.json) · [Q₃₃ multiplicities](https://github.com/Aky-lab/ppl151-bimagic/blob/4106ece131bcbc10d4473ef17c2033fcd4c69ddf/data/centrosymmetric_br28_q33_generic_linear_qq_analysis.json)
3. At the eight other R points the orders coincide. A separate jet computation gives f=−2 and ramification index two, exhausting that fibre. Over −1 the eight geometric points have quadratic coordinates and no rational lift. [Fibre −2](https://github.com/Aky-lab/ppl151-bimagic/blob/4106ece131bcbc10d4473ef17c2033fcd4c69ddf/br28_pencil_minus2_fibre_certificate.md) · [Fibre −1](https://github.com/Aky-lab/ppl151-bimagic/blob/4106ece131bcbc10d4473ef17c2033fcd4c69ddf/br28_pencil_algebraic_fibres_certificate.md)
4. The table was built from the eight linear point ideals and sixteen recovered coordinate vectors. Exact integer dot products with the slice basis, followed by sums over the twelve lines, confirm for every row a common first moment zero, equal second moments and repeated entries. [P coordinates](https://github.com/Aky-lab/ppl151-bimagic/blob/4106ece131bcbc10d4473ef17c2033fcd4c69ddf/solvers/centrosymmetric_br28_q33_generic_linear_qq_live.sing) · [R coordinates](https://github.com/Aky-lab/ppl151-bimagic/blob/4106ece131bcbc10d4473ef17c2033fcd4c69ddf/data/centrosymmetric_br28_q33_recovered_points_prize_audit.json) · [Cell map](https://github.com/Aky-lab/ppl151-bimagic/blob/4106ece131bcbc10d4473ef17c2033fcd4c69ddf/data/centrosymmetric_slice_probe.json)

This count is on the smooth projective degree-28 branch. Counting scheme multiplicities or quotient points gives different numbers.

With a checkout of the pinned source and Python 3.10 or newer, run `python verify_point_table.py PATH_TO_SOURCE` from this directory to reproduce the coordinate and cell checks. The checker compares every displayed row. The cited fibre and covering proofs establish exhaustiveness.
