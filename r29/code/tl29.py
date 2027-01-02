# «"Gymmat" diýip gitseň…»: 24 frames a second, 120 beats a minute = 12 frames a beat.  shot, length, clip (None = a screen), first clip frame
SH=[('A1',20,'spinA',8),('A2',14,'spinA',28),('A3',25,'spinA',57),('A4',25,'spinA',84),('A5',14,'spinA',109),('A6',40,'spinA',136),
    ('B1',36,'teaB',22),('B2',14,'teaB',62),('B3',17,'roof2A',22),('B4',15,'roof2A',47),('B5',33,'roof2A',63),('B6',32,'roof2A',127),('B7',24,'roof2A',166),
    ('B8',26,'railB',1),('B9',36,'railB',57),('B10',56,'glideA',25),
    ('C1',30,'pile2A',26),('C2',24,'pile2A',63),('C3',13,'hundredB',29),('C4',33,'hundredB',50),('C5',24,'runA',29),('C6',12,'runA',61),('C7',24,'runA',90),
    ('D1',34,'arriveA',3),('D2',12,'arriveA',67),('D3',20,'signA',14),('D4',20,'signA',37),('D5',24,'signA',92),('D6',44,'cryA',25),('D7',56,'hugB',4),
    ('E1',24,'bossB',1),('E2',15,'bossB',36),('E3',30,'bossB',69),('E4',22,'bossB',105),('E5',19,'chaseA',29),('E6',18,'chaseB',53),
    ('G1',11,'snapA',10),('G2',13,'snapA',47),('G3',13,'snapA',67),('G4',15,'snapA',93),('H',42,'handA',0),
    ('I1',38,'moversA',16),('I2',22,'moversA',82),('I3',13,'moversA',110),('I4',27,'moversA',133),('N',54,None,0)]
SP={'A2':2.,'A5':2.}                                            # the carousel turns twice as fast while nobody speaks
T={}; STR={}; T0={}; n=0
for s,l,_,_ in SH: T0[s]=n; n+=l
END=n; T0['end']=n; LN={s:l for s,l,_,_ in SH}; CL={s:(c,a) for s,_,c,a in SH}
SRC={}; AU={}
def at_(sh,f): return T0[sh]+(f-CL[sh][1])/SP.get(sh,1.)-AU.get(sh,0)           # clip frame -> film frame
HOOK=T0['A4']-1
STAMP=T0['H']+19                                                # SATYLDY
CARD=T0['N']
# who says what, clip frames of the words: shot, speaker (M young man, O goose, B buyer), from, to, text
SAY=[('A1','O',12,23.5,'Müň manat.'),('A3','O',58,79.5,'Soňky bahasy!'),('A4','M',88.5,97.5,'Gymmat!'),('A6','O',137,172,'Özüme-de\nşoňa düşdi!'),
     ('B4','O',48.8,57,'Bäş ýüz.'),('B5','O',77,94,'Iň soňkusy.'),('B6','M',128.5,156,'Bärik nädip\nçykdyň?!'),('B7','O',168,185.5,'Men guş-a.'),
     ('B8','O',2.3,24.5,'Baha düşdi!'),('B9','O',58.6,78.5,'Menem düşýän!'),
     ('C3','O',31,39,'Ýüz!'),('C4','O',51,75.5,'Iň-iň soňkusy!'),('C5','O',31,41.8,'Elli!'),('C6','O',62,71,'On!'),('C7','O',92,103,'Bäş!'),
     ('D4','O',38.8,53.5,'Bolýar…'),('D5','O',94.8,111,'Mugt äkit.'),('D6','M',40,64,'Bolýar, alýan!'),
     ('E1','B',2,22,'Kreslo näçe?'),('E2','M',38,49,'Müň manat.'),('E3','M',71,97,'Özüme-de\nşoňa düşdi.'),('E4','B',107,120,'Gymmat!'),('E5','O',31,47.3,'Kowala!'),('E6','O',54,68.6,'Kowala!'),
     ('G2','M',49,56,'Surat,'),('G3','M',69,77,'baha,'),('G4','M',94,103,'boldy.'),
     ('I1','O',18.5,49,'Men dört aý\nkowaladym…'),('I2','O',84,101.5,'Amatly näçe?'),('I3','M',112,117,'Mugt.'),('I4','O',135,148,'Gymmat!')]
# the price tag: film frame where the new price stands, the price before, the price now
TAG=[(at_('A1',12),'','1000'),(at_('B4',48.8),'1000','500'),(at_('C3',31),'500','100'),(at_('C5',31),'100','50'),(at_('C6',62),'50','10'),(at_('C7',92),'10','5'),(at_('E2',38),'','1000'),(at_('I3',112),'','MUGT')]
if __name__=='__main__':
    print(T0); print(END,END/24.)
    for s,w,a,b,x in SAY: print(f'{s:3s}{w} {at_(s,a):7.1f} {at_(s,b):7.1f}  shot {T0[s]:5d}..{T0[s]+LN[s]:5d}  {x.replace(chr(10)," ")}')
