\\ The norm-square S-unit classes in the (6,6,3) descent.
K=bnfinit(x^2+11,1); if(bnfcertify(K)!=1,error("uncertified field data"));
S=concat(apply(p->idealprimedec(K,p),[2,3,11])); U=bnfsunit(K,S);
print("S_UNITS=",U[1]); if(U[5][1]!=1,error("nontrivial S-class group"));
v=Mod(x,x^2+11); g=[-1,2,(-1-v)/2,(v-1)/2,v];
if(vector(5,i,nfeltnorm(K,g[i]))!=[1,4,3,3,11],error("norms"));
\\ Use all S-valuations modulo 2 and the nonsquare torsion unit -1.
M=matrix(#S,4,i,j,Mod(idealval(K,g[j+1],S[i]),2));
if(matrank(M)!=4,error("not a basis modulo torsion"));
\\ Products of the two elements of norm 3 represent 3 up to sign.
if(g[3]*g[4]!=3,error("norm class product"));
print("SQRT_MINUS11_SQUARE_NORM_CLASSES=+/-1,+/-2,+/-3,+/-6");
quit()

