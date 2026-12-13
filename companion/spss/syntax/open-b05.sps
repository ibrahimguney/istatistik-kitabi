SET DECIMAL=DOT.
GET DATA /TYPE=TXT
 /FILE='companion/spss/csv/b05.csv'
 /ENCODING='UTF8'
 /ARRANGEMENT=DELIMITED /DELCASE=LINE
 /DELIMITERS="," /QUALIFIER='"'
 /FIRSTCASE=2
 /VARIABLES=rep F8.0 ort5 F24.16 z5 F24.16 ort30 F24.16 z30 F24.16 ort100 F24.16 z100 F24.16.
FILTER OFF.
WEIGHT OFF.
SPLIT FILE OFF.
VARIABLE LABELS rep 'Benzetim tekrar numarasi; ogrenci degildir'.
VARIABLE LEVEL rep (NOMINAL).
VARIABLE LABELS ort5 'n=5 orneklem ortalamasi'.
VARIABLE LEVEL ort5 (SCALE).
VARIABLE LABELS z5 'Standartlastirilmis n=5 ortalamasi'.
VARIABLE LEVEL z5 (SCALE).
VARIABLE LABELS ort30 'n=30 orneklem ortalamasi'.
VARIABLE LEVEL ort30 (SCALE).
VARIABLE LABELS z30 'Standartlastirilmis n=30 ortalamasi'.
VARIABLE LEVEL z30 (SCALE).
VARIABLE LABELS ort100 'n=100 orneklem ortalamasi'.
VARIABLE LEVEL ort100 (SCALE).
VARIABLE LABELS z100 'Standartlastirilmis n=100 ortalamasi'.
VARIABLE LEVEL z100 (SCALE).
EXECUTE.
SAVE OUTFILE='companion/spss/sav/b05.sav'.
