def brand(fr,x,y,s,o=1.):
    r=E.ring(84); dm=E.diamond(84); q=words('Amatly',84,WHITE); w=84+22+q.w-50; X=lambda v:x+(v-w/2)*s
    for dx,dy in ((-3,0),(3,0),(0,-3),(0,3),(0,6)):
        for sp in (E.ring(84,(0,0,0)),E.diamond(84,(0,0,0))): E.draw(fr,sp,X(42)+dx,y+dy,s=s,op=.5*o)
    E.draw(fr,r,X(42),y,s=s,op=o); E.draw(fr,dm,X(42),y,s=s,op=o); E.draw(fr,q,X(84+22-25)+q.w*s/2,y+4,s=s,op=o)
