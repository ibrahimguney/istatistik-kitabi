SET DECIMAL=DOT.
GET DATA /TYPE=TXT
 /FILE='companion/spss/csv/b09.csv'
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
VALUE LABELS school 1 'GP' 2 'MS'.
VALUE LABELS pass10
 0 '10 puanin altinda' 1 '10 puan ve uzerinde'.
VARIABLE LEVEL
 id school sex pass10 (NOMINAL)
 studytime (ORDINAL)
 age absences g1 g2 g3 (SCALE).
FORMATS g3 (F14.9).
EXECUTE.
EXAMINE VARIABLES=g3
 /PLOT=HISTOGRAM /STATISTICS=DESCRIPTIVES
 /CINTERVAL=95.
T-TEST /TESTVAL=10 /VARIABLES=g3
 /CRITERIA=CI(.95).
