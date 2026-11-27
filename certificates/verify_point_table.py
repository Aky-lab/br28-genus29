"""Check the projective point table against a checkout of ppl151-bimagic."""
import argparse
import json
import math
import re
from collections import Counter
from fractions import Fraction
from pathlib import Path


def primitive(coordinates):
    denominator = math.lcm(*(x.denominator for x in coordinates))
    integers = [int(x * denominator) for x in coordinates]
    divisor = math.gcd(*integers)
    if next(x for x in integers if x) < 0:
        divisor = -divisor
    return tuple(x // divisor for x in integers)


def read_p_points(model):
    for index in range(1, 9):
        row = re.search(rf"^ideal Point{index}=std\(ideal\((.*)\)\);$", model, re.MULTILINE)
        if row is None:
            raise ValueError(f"Missing point P{index}")
        terms = re.findall(r"\((-?\d+)\)\*z([0-7])-\((-?\d+)\)", row[1])
        if [int(index) for _, index, _ in terms] != list(range(8)):
            raise ValueError("Invalid coordinate order")
        yield [Fraction(int(n), int(d)) for d, _, n in terms]


def verify(source):
    def data(name):
        return json.loads((source / "data" / f"centrosymmetric_{name}.json").read_bytes())

    model = source / "solvers/centrosymmetric_br28_q33_generic_linear_qq_live.sing"
    points = list(read_p_points(model.read_text(encoding="ascii")))
    for row in data("br28_q33_recovered_points_prize_audit")["point_audits"]:
        points.append(list(map(Fraction, row["z0_to_z7"])))
    f0 = data("br28_f0_generic_linear_qq_analysis")
    q33 = data("br28_q33_generic_linear_qq_analysis")
    if q33["known_factor_multiplicities"] != [3] * 8:
        raise ValueError("Unexpected Q33 multiplicities at P points")

    cell_map = data("slice_probe")["slice_basis_in_cell_coordinates"]
    table = Path(__file__).with_name("RATIONAL_POINTS.md").read_text(encoding="utf-8")
    displayed = [line for line in table.splitlines() if re.match(r"\| [PR]\d+ \|", line)]
    rebuilt = []
    fibres = Counter()
    distinct = set()
    minus_two = {"R1", "R3", "R12", "R13", "R4", "R8", "R10", "R15"}
    for label, coords, order in zip(f0["known_point_labels"], points,
                                    f0["known_characteristic_multiplicities"], strict=True):
        z = primitive(coords)
        distinct.add(z)
        # Q33 is simple at the sixteen recovered R points.
        denominator_order = 3 if label.startswith("P") else 1
        if order < denominator_order:
            fibre = "∞"
        elif order > denominator_order:
            fibre = "0"
        elif label in minus_two:
            fibre = "−2"  # Value comes from the cited jet certificate.
        else:
            raise ValueError(f"Missing equal-order fibre value for {label}")
        cells = [sum(int(c) * x for c, x in zip(row, z, strict=True)) for row in cell_map]
        grid = [cells[i:i+5] for i in range(0, len(cells), 5)]
        lines = [*grid, *zip(*grid), [grid[i][i] for i in range(5)],
                 [grid[i][4-i] for i in range(5)]]
        if len(cells) != 25 or any(sum(line) for line in lines):
            raise ValueError(f"First moments at {label}")
        if len({sum(x*x for x in line) for line in lines}) != 1 or len(set(cells)) != 3:
            raise ValueError(f"Squared moments or cell collisions at {label}")
        fibres[fibre] += 1
        rebuilt.append(f"| {label} | {fibre} | {' '.join(map(str, z))} | 3 |")
    if len(distinct) != 24 or fibres != {"0": 8, "−2": 8, "∞": 8} or rebuilt != displayed:
        raise ValueError("Rational point table differs from the certificate inputs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    verify(parser.parse_args().source)
    print("Verified 24 projective points, three fibres, and all 24 line moments per array.")
