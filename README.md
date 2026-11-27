# Twenty-four rational points on a genus-29 curve from order-five bimagic squares

[Manuscript](br28.pdf) · [TeX](br28.tex) · [Hexagon materials](hexagon/) · [Changelog](CHANGELOG.md) · [Download the full verification supplement](hexagon/verification-supplement.zip)

The smooth residual curve BR28 has exactly eight rational points in each of the fibres over 0, −2 and infinity. Its fibre over −1 has four pairs of quadratic conjugates. The 24 points give centered arrays with three distinct values. Appendix A specifies the curve, pencil and array map, and Appendix B gives every point. Theorem 1 concerns one branch of the moment variety.

## Reproduce the checks

Use Python 3.10 or newer with SymPy 1.14.0. From the repository root run

```sh
python -m pip install sympy==1.14.0
python checks/replay.py
python checks/replay.py --gp gp --singular Singular
```

The first command invoking the checker verifies the three preserved Magma outputs, reconstructs the printed points from the source records, compares their line moments, recomputes the common divisor and resolvent, and runs the finite-field sieves and dyadic checks. The second adds fresh PARI/GP and Singular runs. On Windows pass the actual executable paths. The Singular wrapper substitutes an ordinary integer vector for the small Hilbert coefficient vector for compatibility with Singular 4.0.2. Its specialization check uses the two mutual remainders. The preliminary singular-locus test on the raw quadrics is insufficient. Four subsequent jobs check the saturated Jacobian on its entire candidate locus.

For a live elliptic Chabauty and number-field rank replay run each of the three `certificates/submitted_br28_*.m` files separately in Magma. The corresponding `fresh-*.xml` files preserve the University of Sydney calculator output from Magma V2.29-10. The script `python checks/cremona.py` retrieves the eight generator rows at the pinned ecdata revision using curl. Their primitivity is taken from Cremona's tables.

With elan installed, run

```sh
cd lean
lean Points.lean
lean Sieve.lean
```

The pinned toolchain is Lean 4.30.0. Both files use the standard library and kernel reduction with `by decide`. Points.lean checks 24 normalized, distinct representatives against all 33 generators returned by Singular, and checks the twelve first and second line moments and three distinct values per array. Sieve.lean checks the 32 candidate triples and four survivors modulo 16 and 9. The geometric, rank, index and rational-image arguments use the manuscript and the external algebra systems. To regenerate Points.lean run `python checks/generate_lean.py` at the repository root.

For a fresh derivation of both exact pencil multiplication tables and their analysis records run:

```sh
python checks/rebuild_tables.py --singular Singular
```

The reduced research ZIP contains 70 proof files. Historical notes may cite discovery runs that have been omitted. Historical hashes in those notes describe the original records. The three sanitized analysis records now use relative input names and updated canonical hashes. The numerical data can be regenerated with the command above.

## Evidence and provenance

Extract [research-inputs.zip](supplement/research-inputs.zip) to consult the original equation files, proof notes, scripts and input data with their relative paths preserved. These are research records at [ppl151-bimagic revision 4106ece](https://github.com/Aky-lab/ppl151-bimagic/tree/4106ece131bcbc10d4473ef17c2033fcd4c69ddf). The point-table reconstruction originated in [ppl151reusablity revision 4c232f0](https://github.com/Aky-lab/ppl151reusablity/tree/4c232f03a8365b3936c907b4bd9a0785e038e390). The bundle includes earlier stages where only part of the curve had been settled. Read the manuscript for the combined theorem. All inputs to the replay commands are supplied here except the programs and the optional online table lookup.

| Step | Proof record inside the archive |
|---|---|
| Model and good reduction | br28_prime_smooth_genus29_certificate.md |
| Degree and function field | br28_tetragonal_primitive_certificate.md and br28_tetragonal_exact_v4_certificate.md |
| Squareclasses and finite-group reductions | br28_genus2_squareclass_covering_certificate.md and br28_product_mordell_weil_sieve_certificate.md |
| Four global cases | br28_cover_355_elimination_certificate.md, br28_cover113_global_elimination_referee.md, br28_D3_D6_exact_2isogeny_rank_certificate.md, br28_D3_elliptic_chabauty_execution_note.md, br28_cover663_global_elimination_referee.md |
| Exceptional fibres | br28_pencil_minus2_fibre_certificate.md and br28_pencil_algebraic_fibres_certificate.md |

Build with two passes of `pdflatex -halt-on-error br28.tex`. Akram Younso directed the project. AI agents developed the argument, computations, formal checks and text.

## An invitation to AI research laboratories

I invite researchers interested in AI-assisted mathematical discovery to start with the BR28 paper. It lists every rational point on a genus-29 curve. You can check the coordinates in Lean and follow the separate computer-algebra calculations that rule out any further points.

I am seeking frontier-model access and compute credits to continue this independent programme. One concrete use would be to extend the Lean verification from the point table and local sieve to more of the argument for completeness.

Akram Younso · [Project contact](mailto:AkramYounso@protonmail.com)

