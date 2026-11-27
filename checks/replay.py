"""Replay selected BR28 proof certificates in a fresh temporary directory."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
cert = root / "certificates"

def execute(args, cwd, expected=()):
    p = subprocess.run(list(map(str,args)), cwd=cwd, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    s = (p.stdout+p.stderr).replace("\r\n","\n")
    if p.returncode or any(x not in s for x in expected) or "***   at top-level" in s:
        raise RuntimeError(f"{args}\n{s[-3000:]}")
    print("OK", Path(args[-1]).name)
    return s

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--singular",help="path or command for Singular")
    parser.add_argument("--gp",help="path or command for PARI/GP")
    opts=parser.parse_args()
    records={
        "cover113_EBC_Broot_complete":["INDEX_INTEGER 120","SATURATION_AT_2_3_5 true","RATIONAL_S_IMAGES [ (1 : 0), (1 : 1), (1 : 1) ]","COVER113_BROOT_CLASSIFICATION_OK"],
        "D3_elliptic_chabauty":["INDEX_INTEGER 8","RATIONAL_S_IMAGES [ (0 : 1), (1/2 : 1), (1/2 : 1) ]","No more candidates left."],
        "cover663_bc_croot_rank0":["RANK_BOUNDS 0 0","TORSION_ORDER 2","FINITE_RATIONAL_S_IMAGE_COUNT 0","COVER663_CROOT_CLASSIFICATION_OK"]}
    for name,markers in records.items():
        doc=ET.parse(cert/f"fresh-{name}.xml")
        assert doc.findtext("./headers/version")=="2.29-10"
        out="\n".join(x.text or "" for x in doc.findall("./results/line"))
        assert all(m in out for m in markers) and "Runtime error" not in out
        print("OK Magma record",name)
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        with zipfile.ZipFile(root/"supplement/research-inputs.zip") as archive:
            archive.extractall(work)
        execute([sys.executable,cert/"verify_point_table.py",work],work,["Verified 24"])
        for name in ["verify_centrosymmetric_br28_pencil_shared_divisor",
                     "analyze_centrosymmetric_br28_tetragonal_quadratic_subcovers_qq",
                     "audit_centrosymmetric_br28_minus1_quadratic_tangents",
                     "derive_centrosymmetric_br28_pencil_boundary_values",
                     "audit_br28_quotient_squareclass_coverings",
                     "audit_br28_cover113_broot_gamma_product_link",
                     "audit_br28_gamma_product_mw_link",
                     "audit_br28_cover663_croot_gamma_product_link",
                     "verify_br28_D3_dyadic_hensel","verify_br28_D3_D6_exact_rank"]:
            execute([sys.executable,work/"solvers"/(name+".py")],work)
        sys.path.insert(0,str(work/"solvers"))
        import audit_br28_product_mw_sieve as sieve
        for cover, model in sieve.COVERS.items():
            model["base_shift"] ^= 1
            assert sieve.audit_prime_cover(13,cover)["diagonal_base_indices"]==[]
        print("OK opposite torsion cosets at 13")
        if opts.gp:
            execute([opts.gp, '-q', '-f', cert/'sqrt_minus11_units.gp'], work,
                    ['SQRT_MINUS11_SQUARE_NORM_CLASSES=+/-1,+/-2,+/-3,+/-6'])
            execute([opts.gp, '-q', '-f', cert/'class_groups.gp'], work,
                    ['CERTIFIED 5 h=2 h_S=1', 'CERTIFIED 11 h=1 h_S=1'])
            for name,marker in [("cover_355_elimination","AB15_RANK_BOUNDS=0,0"),
                                ("D3_dyadic_hensel","N=8 d=w chart_count=0"),
                                ("Dgamma_2isogeny_necessary","gamma=3 phi_necessary_count=4"),
                                ("sqrt_minus5_gamma_collection","GENERATOR_NORMS=")]:
                execute([opts.gp,"-q","-f",work/"solvers"/f"audit_br28_{name}.gp"],work,[marker])
        if opts.singular:
            def sing(path,markers):
                # Only a small Hilbert coefficient vector needs to fit a machine integer.
                target=work/path.name
                target.write_text(path.read_text().replace("bigintvec","intvec"),encoding="ascii")
                return execute([opts.singular,"-q",target],work,markers)
            basis=sing(cert/"curve.sing",["BASIS_BEGIN","BASIS_END"])
            def block(text):
                return text.split("BASIS_BEGIN\n",1)[1].split("\nBASIS_END",1)[0]
            assert block(basis)==block((cert/"basis.txt").read_text())
            jobs={"direct_qq":"MARK_DIRECT_QQ_CORRECTED_ACCEPTED\n1",
                  "equidim_ehv_mod101":"MARK_BR28_EQUIDIM_MOD101_ACCEPTED\n1",
                  "smooth_specialization_mod101":"MARK_SPECIALIZATION_MUTUAL_REMAINDER_SIZES\n0\n0",
                  "generic_integrality_mod101_fast":"MARK_GENERIC_INTEGRALITY_ACCEPTED\n1",
                  "minus2_jet_qq":"MARK_BR28_MINUS2_JET_ACCEPTED\n1",
                  "v4_fixed_qq":"MARK_V4_FIXED_QQ_ACCEPTED\n1",
                  "tetragonal_fibre2_mod101":"MARK_QUAD_PRIMITIVE_GUARD\n1",
                  "tetragonal_relation_identity_qq_a437eeb43cf4":"MARK_EXACT_Q_REMAINDER_ZERO\n1"}
            for i in range(1,5):
                jobs[f"smooth_mod101_candidate_{i}"]=f"JOB_{i}_ACCEPTED\n1"
            for name,marker in jobs.items():
                sing(work/"solvers"/f"centrosymmetric_br28_{name}.sing",[marker])

if __name__=="__main__":
    main()



