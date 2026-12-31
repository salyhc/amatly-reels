import {T} from './city.js';
const MARB=['#f2eee6','#f6f3ec','#efe9de','#f4f1ea','#ece6da'];
const base={road:'#4b4540',grass:'#7f9a3c',grass2:'#71883a',path:'#d8cfc0',kerb:'#f1efe9',kerb2:'#c9c5bd',line:'#f7f5ee',lamp:'#f7f8f8',gold:'#d8a13a',frame:'#fbfaf6',marble:'#f3efe7',glass:['#3d4b5c','#46566a','#334152','#56687c'],strip:'#2f5f93',car:'#fafafa',
  thuja:['#6f8d4a','#7b9950','#668345'],hedge:['#5c4a34','#6d5a38','#4f6b35'],pine:['#2f4a35','#38553a','#2a4433','#40603d'],cypress:['#4f7468','#5a7f70','#466a60'],bush:['#a7a03d','#c0a63a','#7f8f3d','#8b9a45'],marbles:MARB,roofs:['#dfe3e6','#8c3b33','#4f8a6d','#e9e5da'],ground:'#8c8a62'};
const V=(x,y,z)=>new T.Vector3(x,y,z);
const houses=(list)=>({tower,pavilion,at,th,pick,rr,K})=>{ for(const [kind,s,o,x] of list){ const sg=o<0?1:-1; const ry=(o<0?Math.PI/2:-Math.PI/2)-th(s)+(x.r||0); if(kind=='t') tower(at(s,o),ry,{w:34,d:18,f:12,t:0,k:'dome',gw:3.2,c:pick(MARB),roof:'#e4e6e6',...x}); else pavilion(at(s,o),ry,{r:15,a:2.1,b:9,c:pick(MARB),...x}); } };
export const scenes={
 morning:{seed:21,fov:60,cam:({at})=>({pos:at(-22,31,41),look:at(300,-7,33),focus:at(190,0,0)}),shift:-.30,
  path:s=>s<60?0:-(-0.000001*0)+ (t=>95*(1-Math.cos(t*1.9))*.62*Math.exp(-Math.pow(t/2.6,4)) )(Math.max(0,(s-60)/330)),
  colors:base,sun:{d:[.86,.42,-.12],c:'#ffe9c9',i:3.7,area:360},amb:{sky:'#b9cff5',gr:'#b7ab95',i:1.75},
  sky:{hor:'#cfe0f2',mid:'#6fa3df',top:'#2b62b4',k1:'.16',k2:'.62',glow:'#fff0d2',g1:'.10',g2:'.0',clouds:`{ vec2 q=vec2(atan(d.x,-d.z)*3.,d.y*9.); float m=smoothstep(.55,.78,fb(q*vec2(1.7,2.6)+vec2(3.1,1.7))*(1.-smoothstep(.0,.55,length((q-vec2(.15,1.55))*vec2(1.6,3.2))))*1.55); c=mix(c,vec3(1.,.99,.97),m*.95); }`},
  fog:{d:15000,c:'#9dbbe2',c2:'#d5dde4',p:'1.1'},mount:{z:4300,h:1250,x:0,lo:'.30,.29,.17',mi:'.27,.27,.22',hi:'.30,.31,.33',snow:['430.','640.','420.']},
  houses:houses([['t',118,-74,{w:30,t:1,k:'flat',f:12}],['p',185,-52,{r:13,a:1.7}],['t',232,-78,{w:36,t:0,k:'hip',f:13}],['t',300,-82,{w:30,t:2,f:12,k:'dome'}],['p',350,-54,{}],['t',392,-84,{w:40,t:0,k:'dome',f:12}],['t',470,-82,{w:32,t:1,k:'hip'}],['t',545,-84,{w:36,t:2,k:'dome'}],['t',640,-84,{}],['t',735,-84,{t:2}],['t',60,96,{w:30,t:1,k:'dome'}],['p',118,52,{r:14,a:2.0}],['p',255,54,{r:13}],['t',300,84,{w:34,t:2,k:'dome',f:12}],['t',372,86,{w:32,t:0,k:'hip'}],['t',455,86,{w:36,t:0,k:'dome'}],['t',560,86,{t:1}],['t',650,88,{t:2}],['t',760,88,{}]]),
  cars:[[62,-13.2,-1],[96,3.2,1],[140,15.6,1],[205,-16.4,-1],[250,-1.8,1],[330,4.8,1],[410,16,1],[500,-15,-1]],ao:2.4},
};
