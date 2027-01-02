# "Dostuň surata düşürende…": 24 frames a second, 120 beats a minute = 12 frames a beat.  shot, length, clip (None = a photo or a screen), first clip frame
T={}; STR={}
SH=[('A1',30,'backA',2),('A2',24,'backA',53),('A3',26,'backA',104),('A4',16,'backA',132),
    ('B1',20,'splashA',4),('B2',22,'legsB',0),('P1',24,None,0),('B3',24,'splashA',75),
    ('C1',24,'crossA',12),('C2',24,'crossA',65),('C3',12,'cross_wideA',42),('C4',24,'crossB',111),('C5',18,'crossA',152),('P2',18,None,0),
    ('D1',30,'artB',27),('D2',30,'artB',78),
    ('E1',12,'alleyB',46),('P3',12,None,0),('E2',12,'roofA',50),('P4',12,None,0),
    ('F1',14,'rainbowA',2),('F2',52,'rainbowA',24),
    ('G1',18,'hangA',6),('G2',18,'lieB',20),('G3',12,'hangA',66),('P5',18,None,0),
    ('H1',30,'whereA',2),('H2',30,'whereA',54),('H3',30,'whereA',122),
    ('I1',36,'where2B',16),('I2',24,'where2B',58),('J',60,'handA',0),
    ('K1',48,'buyersB',34),('K2',12,'buyersB',98),
    ('L1',24,'socksA',0),('L2',12,'socksA',47),('L3',12,'socksA',77),('L4',12,'socksA',110),('P6',30,None,0),
    ('M1',36,'headB',17),('M2',30,'headB',87),('M3',18,'headB',131),('N',102,None,0)]
T0={}; n=0
for s,l,_,_ in SH: T0[s]=n; n+=l
END=n; T0['end']=n; LN={s:l for s,l,_,_ in SH}; CL={s:(c,a) for s,_,c,a in SH}
SRC={}; AU={}
def at_(sh,f): return T0[sh]+f-CL[sh][1]-AU.get(sh,0)           # clip frame -> film frame
HOOK=T0['A4']-2
DINGS=[T0['I1']+1,T0['I1']+7,T0['I1']+13]                       # the phone rings three times
STAMP=[T0['J']+k for k in (14,20,26,32,38)]                     # SATYLDY on the five ads
SUR,BAH,BOL=T0['N']+6,T0['N']+24,T0['N']+42; HIT=BOL+6; CARD=T0['N']+60     # Surat. Baha. Boldy. (the stamp hits on HIT) / the name
# who says what, clip frames of the words: shot, speaker (M young man, O goose, B buyer), from, to, text
SAY=[('A1','O',7,25.5,'Yza süýş.'),('A2','O',55,74.5,'Ýene.'),('A3','O',105,116,'Ýene.'),
     ('B3','O',77.5,96.5,'Gowy düşdüň.'),
     ('C1','O',15,27,'Bir…'),('C2','O',68,84,'Iki…'),('C4','O',113,132,'Iki ýarym…'),('C5','M',154,167,'Bol-a!'),
     ('D1','M',34,55.5,'Kelläm hany?!'),('D2','O',79,107,'Bu… sungat.'),
     ('F1','M',3,12,'Seret,'),('F2','M',28.5,75,'Seret, älemgoşar!\nŞonam düşür!'),
     ('H1','M',4,29,'Älemgoşar hany?!'),('H2','O',56,80.5,'Ony kim aljak?'),('H3','M',129.5,147.5,'Kim… aljak?!'),
     ('I1','O',37,50.5,'Satyldy.'),('I2','M',60,79.5,'Näme satyldy?!'),
     ('K1','B',36,79,'Salam! Kurtka\nüçin geldim.'),
     ('L2','O',48.5,58.6,'Bir,'),('L3','O',77,89,'iki,'),('L4','O',110.5,121,'üç.'),
     ('M1','O',19,52.6,'Ine, indi\ngowy düşdüň.'),('M2','M',89,112.5,'Kelläm\nýerinde!')]
# the slogan at the end comes from another clip: sloganB, clip frames of the words, film frame
SLO=[(36,45.5,SUR,'Surat,'),(70,81,BAH,'baha,'),(113,124,BOL,'boldy!')]
for _j,(_a,_b,_t,_x) in enumerate(SLO): CL[f'w{_j}']=('sloganB',_a); T0[f'w{_j}']=_t; LN[f'w{_j}']=18
if __name__=='__main__':
    print(T0); print(END,END/24.)
    for s,w,a,b,x in SAY: print(f'{s:3s}{w} {at_(s,a):7.1f} {at_(s,b):7.1f}  shot {T0[s]:5d}..{T0[s]+LN[s]:5d}  {x.replace(chr(10)," ")}')
