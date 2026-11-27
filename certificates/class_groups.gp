\\ Certify the number-field data used in both quadratic descents without GRH.
for(i=1,2,{d=[5,11][i];K=bnfinit(x^2+d,1);if(bnfcertify(K)!=1,error("class group not certified"));if(K.no!=[2,1][i],error("unexpected class number"));S=concat(apply(p->idealprimedec(K,p),[2,3,d]));U=bnfsunit(K,S);if(U[5][1]!=1,error("unexpected S-class number"));print("CERTIFIED ",d," h=",K.no," h_S=",U[5][1]);});
quit()
