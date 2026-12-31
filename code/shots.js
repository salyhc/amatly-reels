import {T} from './city.js'; const V=(x,y,z)=>new T.Vector3(x,y,z), sm=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x);};
export const shots={
 // flight over the white city, day becomes night
 fly:{scene:'flight',pics:['07_From_the_air_day','08_From_the_air_night'],dur:6,wave:.9,night:1,water:[0,0,11,.95],water2:[-128,-150,8.6,.95],patch:[0,0,.268,.262],pshift:[.155,0],
  carSpeed:c=>c.d<0&&c.s>0?Math.min(13.5,Math.max(0,(c.s-54)/7)):c.d>0&&c.s<0?Math.min(13.5,(-c.s-54)/7):13.5,
  at:(t,{c0})=>{ const u=t/6, e=u*.9+.1*sm(0,1,u); const f=V(11*e,-31*e,-100*e); return {pos:c0.position.clone().add(f),look:V(-6+16*e,40-40*e,-150-120*e),shift:-.10,roll:.02*Math.sin(u*3.1),k:sm(.30,.72,u),drift:-.012*u}; }},
 // one avenue, four lights: morning, sunset, night, snow
 year:{scene:'morning',pics:['01_Avenue_morning','02_Avenue_sunset','03_Avenue_night','04_Avenue_snow'],dur:8,lit:[0,.55,1,0],tint:[[1,1,1],[1,.90,.84],[.56,.60,.74],[.93,.96,1.02]],snow:[0,0,0,1],
  at:(t,{city})=>{ const u=t/8,e=u*.9+.1*sm(0,1,u); return {pos:city.at(-6+15*e,29.5-2.2*e,40-2.4*e),look:city.at(300,-9+3*e,30-1.4*e),shift:-.26,k:sm(1.0,2.2,t)+sm(3.1,4.3,t)+sm(5.3,6.5,t),drift:-.014*u}; }},
};
