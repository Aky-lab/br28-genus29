"""Assemble the TeX source and replication bundle for deposit."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
root=Path(__file__).resolve().parents[1]
def bundle(name,files):
    with ZipFile(root/'hexagon'/name,'w',ZIP_DEFLATED) as z:
        for f in sorted(files):
            z.write(f,f.relative_to(root))
bundle('manuscript-source.zip',[root/f for f in ['br28.tex','forms.tex','points.tex']])
bundle('verification-supplement.zip',[root/'README.md',root/'CHANGELOG.md']+
       [f for d in ['lean','certificates','checks','supplement'] for f in (root/d).glob('*')
        if f.is_file() and f.suffix not in {'.tmp','.olean'}])

