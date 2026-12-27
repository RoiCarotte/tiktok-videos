// photo de profil : Milo et Lina devant le couloir ; EP=profil node filme.mjs stills 0,.3,.6
export default k=>{const{THREE,sc,vue,place,pose,lina,GARCON,A,persos}=k,m=lina(GARCON);persos.push(m);
const duo=(lu,z)=>t=>{place(A,.2,-2.5,-.16);place(m,-.2,-2.53,.16);
  pose(A,{t:1,cligne:0,peur:.35,sourire:.7,re:[-.12,.12],tz:-.09,bras:[[0,.1,0],[0,.1,0]]});pose(m,{t:1,cligne:0,peur:.35,sourire:lu?1:.7,re:[.12,.12],lueur:lu,tz:.09,bras:[[0,.1,0],[0,.1,0]]});vue([0,1.62,-2.5+z],[0,1.6,-2.5],34)};
return{PLANS:[[0,duo(0,3.0)],[.25,duo(1,3.0)],[.55,t=>{place(A,0,-2.5);pose(A,{t:1,cligne:0,peur:.2,sourire:1,re:[0,.05],tz:.1,bras:[[0,.1,0],[0,.1,0]]});A.yeux[1].lueur.material.opacity=1;vue([0,1.6,-1.15],[0,1.585,-2.5],36)}]],etat:()=>({porte:1,couloir:true,noir:.62})}}
