// Fail-closed exact classification of the surviving gamma=6 C-root cubic.
// Intended for official Magma V2.29-10 or later.

Q := Rationals();
Qx<x> := PolynomialRing(Q);
K<v> := NumberField(x^2+11);
alpha := (7+v)/12;
alphabar := (7-v)/12;
KS<s> := PolynomialRing(K);
B := 6*s^2-10*s+5;

// From W^2=6(s-alpha), y^2=2*B*C and
// C=12(s-alpha)(s-alphabar), put eta=y/W and q=eta/2.
// Then q^2=B(s)(s-alphabar).  With X=6(s-alphabar), Y=6q:
A2 := -3-v;
A4 := (9+3*v)/2;
E := EllipticCurve([ K | 0,A2,0,A4,0 ]);

Xmap := 6*(s-alphabar);
assert Xmap^3+A2*Xmap^2+A4*Xmap eq 36*B*(s-alphabar);

print "MAGMA_VERSION", GetVersion();
print "MODEL", aInvariants(E);
print "MAP", "X=6*(s-alphabar), Y=3*y/W, s=alphabar+X/6";
lo, hi := RankBounds(E);
print "RANK_BOUNDS", lo, hi;
assert lo eq 0 and hi eq 0;

T, mp := TorsionSubgroup(E);
print "TORSION_INVARIANTS", Invariants(T);
print "TORSION_ORDER", #T;
assert #T eq 2;

O := E!0;
pointCount := 0;
rationalImageCount := 0;
finiteRationalImageCount := 0;
for g in T do
    P := mp(g);
    pointCount +:= 1;
    print "POINT", P;
    if P eq O then
        rationalImageCount +:= 1;
        print "S_IMAGE", "INFINITY", "RATIONAL", true, "BOUNDARY", true;
    else
        sK := alphabar + P[1]/6;
        israt, sr := IsCoercible(Q,sK);
        print "S_IMAGE", sK, "RATIONAL", israt;
        if israt then
            rationalImageCount +:= 1;
            finiteRationalImageCount +:= 1;
            // A rational point of the original cover must pass all three
            // singleton-square tests in the s-coordinate.
            Bs := 6*sr^2-10*sr+5;
            Cs := 12*sr^2-14*sr+5;
            print "FULL_COVER_SQUARES", IsSquare(sr/6),
                  IsSquare(Bs/6), IsSquare(Cs/3);
        end if;
    end if;
end for;

print "POINT_COUNT", pointCount;
print "RATIONAL_S_IMAGE_COUNT", rationalImageCount;
print "FINITE_RATIONAL_S_IMAGE_COUNT", finiteRationalImageCount;
assert pointCount eq 2;
assert rationalImageCount eq 1;
assert finiteRationalImageCount eq 0;
print "COVER663_CROOT_CLASSIFICATION_OK";
