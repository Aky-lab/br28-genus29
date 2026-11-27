import Std
namespace BR28
abbrev Triple := Nat × Nat × Nat
def classes := [1,2,3,5,6,10,15,30]
def triples : List Triple := classes.flatMap fun a => classes.flatMap fun b =>
  (classes.filter (fun c => c % 2 == 1 && ([2,3,5] : List Nat).all (fun p => (([3,a,b,c].filter (fun x => x % p == 0)).length % 2) == 0))).map
    (fun c => (a,b,c))
def isTwist (q d v : Nat) := (List.range q).any fun x => (d*x*x) % q == v % q
def accepts (p q : Nat) (t : Triple) : Bool := Id.run do
  let chart := (List.range q).map (fun a => (a,1)) ++
    ((List.range q).filter (fun b => b % p == 0)).map (fun b => (1,b))
  return chart.any fun (a,b) =>
    isTwist q t.1 ((a+b)*(a+2*b)) &&
    isTwist q t.2.1 (a*a+2*a*b+6*b*b) &&
    isTwist q t.2.2 (3*a*a+2*a*b+4*b*b) &&
    isTwist q 1 ((q-3)*a*b*(a*a+2*b*b))
set_option maxRecDepth 100000
set_option maxHeartbeats 0
theorem formal_count : triples.length = 32 := by decide
theorem local_survivors :
    triples.filter (fun t => accepts 2 16 t && accepts 3 9 t) =
    [(1,1,3),(2,6,1),(3,5,5),(6,6,3)] := by decide
end BR28


