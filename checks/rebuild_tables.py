"""Recompute the pencil multiplication tables and compare their analyses exactly."""
from pathlib import Path
import argparse,json,shutil,sys,tempfile
from zipfile import ZipFile
from replay import root, execute

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--singular", default="Singular")
    args=p.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        with ZipFile(root/"supplement/research-inputs.zip") as z:
            z.extractall(work)
        job=work/"export"
        job.mkdir()
        for n in ["q33_generic_linear_qq_live","f0_authenticated_export_qq"]:
            f=work/"solvers"/f"centrosymmetric_br28_{n}.sing"
            (job/f.name).write_text(f.read_text().replace("bigintvec","intvec").replace("/workspace/",""),encoding="ascii")
        with (job/"centrosymmetric_br28_f0_authenticated_export_qq.sing").open("a", encoding="ascii") as script:
            script.write("\nquit;\n")
        execute([args.singular,"-q","centrosymmetric_br28_f0_authenticated_export_qq.sing"],job,[
            "MARK_Q33_QQ_GENERIC_LINEAR_EXPORT_ACCEPTED\n1",
            "MARK_F0AUTH_QQ_ENGINE_FINISHED\n1"])
        for table,original,script in [("q33","q33","q33"),("f0fast","f0_authenticated","f0")]:
            name=f"centrosymmetric_br28_{table}_generic_linear_multiplication_qq.txt"
            supplied=work/"data"/name
            generated=job/name.replace("_"+table+"_","_"+original+"_")
            if generated.read_text().splitlines()!=supplied.read_text().splitlines():
                raise ValueError(f"Reconstructed {table} table differs")
            output=work/(table+".json")
            execute([sys.executable, work/"solvers"/f"analyze_centrosymmetric_br28_{script}_generic_linear_qq.py",
                     "--input",supplied,"--output",output],work)
            expected=work/"data"/f"centrosymmetric_br28_{table}_generic_linear_qq_analysis.json"
            if json.loads(output.read_bytes())!=json.loads(expected.read_bytes()):
                raise ValueError(f"Reconstructed {table} analysis differs")
            print("Matched table and analysis:",table)
if __name__=="__main__":
    main()

