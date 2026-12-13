SET DECIMAL=DOT.
GET DATA /TYPE=TXT
 /FILE='companion/spss/csv/b07.csv'
 /ENCODING='UTF8'
 /ARRANGEMENT=DELIMITED /DELCASE=LINE
 /DELIMITERS="," /QUALIFIER='"'
 /FIRSTCASE=2
 /VARIABLES=id F8.0 school F8.0 sex F8.0 age F8.0
 studytime F8.0 absences F8.0 g1 F8.0 g2 F8.0
 g3 F8.0 pass10 F8.0.
FILTER OFF.
WEIGHT OFF.
SPLIT FILE OFF.
VARIABLE LABELS
 g3 'Yil sonu matematik notu'
 pass10 'Yil sonu notu 10 veya uzerinde'.
VALUE LABELS pass10
 0 '10 puanin altinda' 1 '10 puan ve uzerinde'.
VARIABLE LEVEL
 id school sex pass10 (NOMINAL)
 studytime (ORDINAL)
 age absences g1 g2 g3 (SCALE).
EXECUTE.
FREQUENCIES VARIABLES=pass10.
AGGREGATE /OUTFILE=*
 /BREAK= /n=N /ort=MEAN(g3) /ss=SD(g3)
 /oran=MEAN(pass10).
COMPUTE sh_ort=ss/SQRT(n).
COMPUTE sh_oran=SQRT(oran*(1-oran)/n).
FORMATS n (F8.0).
FORMATS ort ss oran sh_ort sh_oran (F14.9).
LIST VARIABLES=n ort ss sh_ort oran sh_oran.
