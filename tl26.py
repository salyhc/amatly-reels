# "Sugunlar hany?!": Father Frost has sold his reindeer on Amatly, the goose taxi pulls the sleigh alone; the reindeer sit at mum's New Year table. 24 frames a second, 120 beats a minute = 12 frames a beat.  shot, length, clip, first clip frame
T={}; STR={}
SH=[('A1',30,'flyA',2),('A2',30,'flyA',33),('A3',36,'flyA',76),
    ('B1',36,'talkB',1),('B2',36,'talkA',66),('B3',24,'talkA',101),
    ('C1',24,'showB',1),('C2',42,'handA',14),('C3',30,'showA',70),
    ('D1',36,'homeA',12),('D2',48,'homeA',48),('D3',48,'homeA',102),
    ('E1',36,'saladB',26),('E2',30,'saladB',68),
    ('F1',30,'balconyA',2),('F2',36,'balconyA',50),('F3',36,'balconyB',88),('F4',36,'balconyA',142),
    ('G1',54,'feastA',36),('G2',48,'softA',42),
    ('H1',48,'lastB',30),('H2',42,'lastB',78)]
T0={}; n=0
for s,l,_,_ in SH: T0[s]=n; n+=l
END=n; T0['end']=n; LN={s:l for s,l,_,_ in SH}; CL={s:(c,a) for s,_,c,a in SH}
SRC={'C2':'showB'}; AU={'C2':11}          # C2 shows the phone while Father Frost goes on talking
def at_(sh,f): return T0[sh]+f-CL[sh][1]-AU.get(sh,0)           # clip frame -> film frame
CARD=T0['H2']-10; SOLD=T0['C2']+21; METER=T0['H1']+14
# who says what, clip frames of the words: shot, speaker (B Father Frost, O goose, E mother, M young man, R reindeer, A all), from, to, text
SAY=[('A1','B',4.5,23,'Uç, uç!'),('A2','B',37.5,55,'Gijä galdyk!'),('A3','O',79,110,'Ýeke özüm\nçekýän!'),
     ('B1','O',4,29,'Sugunlaryň\nhany?!'),('B2','B',82.5,95,'Satdym.'),('B3','O',104.5,115.5,'Näme?!'),
     ('C1','B',2,18,'Amatly-da.'),('C2','B',29,59.5,'Bir sagatda satyldy!'),('C3','O',76,91.5,'Kim aldy?!'),
     ('D1','E',27,38,'Oglum!'),('D2','E',49.5,87.5,'Men saňa\nsekiz stul diýdim!'),('D3','M',105,142.5,'Sugun stuldan\narzan eken…'),
     ('E1','R',36,51,'Duzy az.'),
     ('F1','B',3.5,28,'Sugunlarym!'),('F2','B',51.5,79,'Ýörüň, gideliň!'),('F3','R',107.5,116.5,'Ýok.'),('F4','R',147,173,'Bärde salat bar.'),
     ('G1','A',37.5,86,'Täze ýylyňyz\ngutly bolsun!'),('G2','E',50,85,'Stuldan\nýumşak eken.')]
if __name__=='__main__':
    print(T0); print(END,END/24.)
    for s,w,a,b,x in SAY: print(f'{s:3s}{w} {at_(s,a):7.1f} {at_(s,b):7.1f}  end of shot {T0[s]+LN[s]:5d}  {x.replace(chr(10)," ")}')
