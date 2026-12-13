INSERT FILE='companion/spss/syntax/open-b08.sps'
 ERROR=STOP.
EXAMINE VARIABLES=g3
 /PLOT=NONE /STATISTICS=DESCRIPTIVES
 /CINTERVAL=95.
FREQUENCIES VARIABLES=pass10.
AGGREGATE /OUTFILE=*
 /BREAK= /n=N /oran=MEAN(pass10).
COMPUTE z=1.959963984540054.
COMPUTE payda=1+z**2/n.
COMPUTE merkez=(oran+z**2/(2*n))/payda.
COMPUTE yari=z*SQRT(oran*(1-oran)/n+z**2/(4*n**2))/payda.
COMPUTE alt=merkez-yari.
COMPUTE ust=merkez+yari.
FORMATS oran alt ust (F10.4).
LIST VARIABLES=n oran alt ust.
