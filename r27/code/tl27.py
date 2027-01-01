# "Merkeze 5 minut": the goose is a flat agent. 24 frames a second, 120 beats a minute = 12 frames a beat.  shot, length, clip, first clip frame
T={}; STR={}
SH=[('A1',48,'flyA',26),('A2',36,'flyA',82),
    ('B',48,'handA',0),('C1',48,'alemB',45),('C2',24,'alemB',97),
    ('T1',30,None,0),('D1',24,'walkB',1),('D2',24,'walkB',41),
    ('T2',24,None,0),('E1',24,'eveA',27),('E2',24,'eveA',67),
    ('T3',24,None,0),('N1',30,'nightA',0),('N2',24,'nightA',47),
    ('T4',24,None,0),('S',78,'snowA',28),
    ('G1',60,'yardA',0),('G2',24,'yardA',76),('G3',42,'yardA',107),
    ('H1',66,'lampB',16),('H2',33,'lampB',115),('H3',21,'lampB',151),
    ('I',54,'backB',22),('J',54,'hand2A',0),
    ('K1',60,'endB',8),('K2',48,'endB',77),('K3',66,'endB',125)]
T0={}; n=0
for s,l,_,_ in SH: T0[s]=n; n+=l
END=n; T0['end']=n; LN={s:l for s,l,_,_ in SH}; CL={s:(c,a) for s,_,c,a in SH}
SRC={'B':'alemB','E2':'nightA'}; AU={'B':-8,'E2':-21}            # B shows the phone while he already speaks; the evening answer borrows the dry voice of the night
def at_(sh,f): return T0[sh]+f-CL[sh][1]-AU.get(sh,0)           # clip frame -> film frame
LAB=[('T2',0,24,'5 sagatdan soň…'),('T3',0,24,'5 günden soň…'),('T4',0,24,'5 hepdeden soň…'),('G1',0,27,'5 aýdan soň…')]   # time labels: shot, from, to, text
CARD=T0['K3']+4; MARK=T0['B']+14; MARK2=T0['J']+14
# who says what, clip frames of the words: shot, speaker (M young man, O goose, A both), from, to, text
SAY=[('A1','O',31,70,'Kwartira bar!'),('A2','O',85.5,114.5,'Merkeze bäş minut!'),
     ('B','M',16.5,30.5,'Bäş minut?!'),('C1','M',50,59.5,'Görkez!'),('C1','O',69.5,88.5,'Ýör, golaýjak.'),
     ('D1','M',6.5,22.5,'Geldikmi?'),('D2','O',44,61.5,'Bäş minut.'),
     ('E1','M',33,45,'Geldikmi?'),('E2','O',49,69,'Bäş minut.'),
     ('N1','M',3.5,25,'Ýene näçe?'),('N2','O',49,69,'Bäş minut.'),
     ('S','A',35.5,48,'Bäş minut.'),('S','M',57,67.5,'…bäş minut.'),
     ('G1','O',1.5,12,'Ine!'),('G1','O',27,53.5,'Merkeze bäş minut!'),('G2','M',79.5,98,'Ýalançy!'),('G3','M',111,145,'Geçen ýyl\nýola çykdyk-a!'),
     ('H1','O',35.5,49.5,'Ýalan däl.'),('H1','O',56,79.5,'Uçsaň, bäş minut.'),('H2','O',131.5,141,'Ýüz manat.'),
     ('I','O',38,70.5,'Aýtdym-a,\nbäş minut!'),
     ('K1','O',13,36.5,'Bir gezek\ngeýlen?!'),('K1','M',49,65,'Ýalan däl.'),('K2','O',84,120,'Berekella,\nşägirdim!')]
if __name__=='__main__':
    print(T0); print(END,END/24.)
    for s,w,a,b,x in SAY: print(f'{s:3s}{w} {at_(s,a):7.1f} {at_(s,b):7.1f}  shot {T0[s]:5d}..{T0[s]+LN[s]:5d}  {x.replace(chr(10)," ")}')
