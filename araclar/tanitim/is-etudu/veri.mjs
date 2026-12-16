import * as C from '/home/claude/video-zaman-etudu/Web/js/core.js';
import fs from 'fs';
const T=[["Koliyi kanaldan al","Take parcel from chute","SVA","Manual","Koli elde, kanaldan kalktığında","Parcel in hand, lifted off the chute","Motion","Kanal ağzına eğimli durdurucu: koli bele yakın dursun, uzanma kısalsın","Angled stop at the chute mouth: parcel rests near waist height, shorter reach",250],
["Etiketi oku ve yön ver","Read label and orient","SVA","Manual","Hat belli olup koli döndürüldüğünde","Lane known and parcel turned","Overprocessing","Etiket el terminali ya da tünel okuyucuyla okunsun, hedef hat ışıkla gösterilsin","Read the label with a handheld or tunnel scanner; light shows the target lane",5900],
["Doğru hatta it","Push to correct lane","VA","Manual","Koli doğru hatta bırakıldığında","Parcel released into the correct lane","","Ağır torbalar (15 kg üstü) ayrı kanala ayrılsın; itme yerine makaralı geçiş","Route heavy bags (over 15 kg) to a separate chute; roller transfer instead of pushing",1600],
["Koli bekle","Wait for parcel","NVA","Wait","Yeni koli kanala düştüğünde","Next parcel drops into the chute","Waiting","Akış dengesiz: tek operatör iki komşu kanala baksın, boş süre azalsın","Uneven flow: one operator covers two adjacent chutes to cut idle time",9000]];
const A=[[0.0,0.5,0,1,105],[0.5,1.25,1,1,100],[1.25,2.0,2,1,105],[2.0,2.5,0,2,105],[2.5,3.0,1,2,100],[3.0,3.5,2,2,105],[3.5,5.25,0,3,90],[5.25,6.5,1,3,95],[6.5,8.75,2,3,90],[8.75,9.5,3,3,null],[9.5,12.0,0,4,95],[12.0,13.25,1,4,100],[13.25,14.25,2,4,100],[14.5,15.25,2,5,null,'X'],[15.25,19.5,3,5,null],[19.5,20.0,0,5,105],[20.0,20.75,1,5,100],[20.75,22.25,2,5,100]];
const B=[[0.0,0.75,0,1,100],[0.75,1.25,1,1,100],[1.25,2.0,2,1,105],[2.0,2.25,0,2,105],[2.25,3.0,1,2,100],[3.0,3.5,2,2,105],[3.5,5.0,0,3,90],[5.0,6.25,1,3,95],[6.25,8.5,2,3,90],[8.5,9.5,3,3,null],[9.5,11.75,0,4,95],[11.75,13.0,1,4,100],[13.0,14.25,2,4,100],[14.5,15.25,2,5,null,'X'],[15.25,19.25,3,5,null],[19.25,20.0,0,5,105],[20.0,21.0,1,5,100],[21.0,22.25,2,5,100]];
for(const en of [0,1]){
 const st=T.map(r=>({Name:r[en],Classification:r[2],Type:r[3],Note:r[4+en],Waste:r[6],Idea:r[7+en],FrameMs:r[9],Station:'1'}));
 const obs=R=>R.map(([s,e,i,c,r,x])=>C.newObservation({StartMs:s*1000,EndMs:e*1000,Step:T[i][en],Classification:T[i][2],Cycle:c,Excluded:!!x,...(r?{Rating:r}:{})}));
 const base={Frequency:new Map([[T[3][en],2]]),Steps:st,Takt:4,Settings:{...C.newSettings(),Allowance:11,AllowanceMethod:process.argv[2]||'shift'},AllowanceParts:{Personal:5,Fatigue:4,Delay:2},Basis:'confirmed',Modules:["Balance","Work","Ideas","Cards"],Video:'kargo.mp4',ExpectedVideoName:'kargo.mp4',
  Info:{Operator:en?'Operator A':'Operatör A',Station:en?'Sort chute 3':'Ayrıştırma kanalı 3',Shift:en?'Day':'Gündüz',Date:'2026-11-26',Observer:'Y. Durak'}};
 const cats=[["İncele ve iplik temizle","Inspect and trim threads","VA",26,[[0,13],[22.6,34.4]]],["Kumaşı al ve taşı","Fetch and carry fabric","NVA",5,[[13.3,19.4]]],["Ser ve düzelt","Spread and smooth","SVA",3,[[19.6,22.4]]],["Katla ve istifle","Fold and stack","SVA",6,[[34.6,39.2]]]];
 const smp=[];for(const c of cats)for(let k=0;k<c[3];k++){const w=c[4][k%c[4].length];smp.push({AtMs:Math.round((w[0]+(w[1]-w[0])*((k*0.618+.13)%1))*1000),Category:c[en]})}
 smp.sort((a,b)=>a.AtMs-b.AtMs);
 const mk=(id,code,name,x)=>C.toRecord(C.newStudy({...base,Id:id,Code:code,Name:name,...x}));
 const r=[mk('a1','AYR-01',en?'Parcel sorting — chute station':'Kargo ayrıştırma — kanal başı',{Observations:obs(A),Updated:"2026-12-16T09:10:00Z"}),
  mk('a2','AYR-01B',en?'Parcel sorting — chute station (observer 2)':'Kargo ayrıştırma — kanal başı (2. gözlemci)',{Observations:obs(B),Updated:'2026-12-16T09:05:00Z',Info:{...base.Info,Observer:en?'Observer 2':'2. gözlemci'}}),
  mk('o1','ORN-01',en?'Textile inspection table — work sampling':'Tekstil kontrol masası — iş örneklemesi',{StudyType:'sampling',Categories:cats.map(c=>({Name:c[en],Classification:c[2]})),Samples:smp,Steps:[],Takt:null,Modules:null,Settings:C.newSettings(),AllowanceParts:{},Basis:"",Frequency:new Map(),Info:{Station:en?"Inspection table":"Kontrol masası"},Video:"tekstil.mp4",ExpectedVideoName:'tekstil.mp4',Updated:'2026-12-16T09:15:00Z'})];
 fs.writeFileSync(`v_${en?'en':'tr'}.json`,JSON.stringify(r));
}
