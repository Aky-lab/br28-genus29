"""Translate the exact Singular basis and printed table to Lean syntax."""
import re
from pathlib import Path
root = Path(__file__).resolve().parents[1]
lines = (root/'certificates/basis.txt').read_text().splitlines()
polys = lines[lines.index('BASIS_BEGIN')+1:lines.index('BASIS_END')]
rows = [list(map(int, line.split('|')[3].split())) for line in
        (root/'certificates/RATIONAL_POINTS.md').read_text(encoding='utf-8').splitlines()
        if re.match(r'\| [PR]\d+ \|',line)]
assert len(polys)==33 and len(rows)==24
s = """import Std
set_option maxRecDepth 100000
set_option maxHeartbeats 0
namespace BR28
def rows : List (List Int) := """+str(rows)+"""
theorem normalized_distinct :
    rows.length = 24 ∧ rows.Nodup ∧
    rows.all (fun r => r.length == 8 && r.find? (· != 0) == some 1) = true := by decide
"""
def balance(ts):
    if len(ts)==1: return ts[0]
    i=len(ts)//2
    return '('+balance(ts[:i])+' + '+balance(ts[i:])+')'
for i,line in enumerate(polys):
    assert re.fullmatch(r'[z0-7\d+*^-]+',line)
    terms=re.findall(r'[+-]?[^+-]+',line)
    s+=f'\ndef gen{i} (r : List Int) : Int :=\n'
    for j in range(8):
        if f'z{j}' in line: s+=f'  let z{j} := r[{j}]!\n'
    s+='  '+balance(['(-('+t[1:]+'))' if t.startswith('-') else t.lstrip('+') for t in terms])+'\n'
    s+=f'theorem vanishes{i} : rows.all (fun r => gen{i} r == 0) = true := by decide\n'
s += """def firstCells : List (List Int) := [[0, 0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, -1, 0], [0, 0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, -1, -1, 1, -1], [0, 0, 0, -1, 0, 0, 0, 0], [0, 0, -1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0, 0], [-1, 0, 0, 0, 0, 0, 0, 0], [1, -1, 1, 1, 0, 0, 0, 0], [1, -1, 1, 2, -1, -1, 1, -2], [-1, 0, 1, 0, 1, 0, 1, 0]]
def cells (r : List Int) : List Int :=
  let v := firstCells.map (fun c => (List.zipWith (· * ·) c r).sum)
  v ++ [0] ++ v.reverse.map (fun x => -x)
def lineIndices : List (List Nat) :=
  let k := List.range 5
  (k.map (fun i => k.map (fun j => 5*i+j))) ++
    (k.map (fun j => k.map (fun i => 5*i+j))) ++
    [k.map (fun i => 6*i), k.map (fun i => 4+4*i)]
def momentsOK (r : List Int) : Bool :=
  let v := cells r
  let lines := lineIndices.map (fun ix => ix.map (fun i => v[i]!))
  v.eraseDups.length == 3 && lines.all (fun l => l.sum == 0) &&
    (lines.map (fun l => (l.map (fun x => x*x)).sum)).eraseDups.length == 1
theorem all_arrays : rows.all momentsOK = true := by decide
end BR28
"""
(root/'lean/Points.lean').write_text(s,encoding='utf-8')
