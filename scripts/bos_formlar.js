/* Duruş'un kendi basılı formunun (durusModel / genelModel) boş hâli. Sayfanın içinde çalışır; scripts/rehber_formlari_durus.py çağırır.
   Aynı form iki farklı kayıtla kurulur: bir seçenek ikisinden en az birinde seçili değildir, hücrenin seçilmemiş hâli oradan alınır.
   Elle ya da Excel'de doldurulacak hücreler jeton taşır: §m işaret kutusu, §t ara skor, §r sonuç, §g serbest giriş, §A/§B/§C tablo hücresi. */
window.bosForm=(k,acik)=>{
  const durus=['reba','rula','owas'].includes(k), kopya=x=>JSON.parse(JSON.stringify(x));
  const kayit=(ov,adj)=>({type:'posture',task:acik,ov,adj:{...kopya(ADJ0),work:Object.keys(WORK).find(w=>WORK[w]===k),...adj},points:{},created:'2026-12-16T00:00:00Z'});
  const hep=v=>({shock:v,trunkTwist:v,trunkSide:v,neckTwist:v,neckSide:v,uaAbd:v,uaRaised:v,uaSupported:v,wristDev:v,actStatic:v,actRepeat:v,actRapid:v,laMidline:v,wristTwistEnd:v});
  let V;
  if(durus){
    const bos=kayit({},{}), a=kayit({trunk:0,neck:0,ua:0,la:80,wr:0,kn:0},{...hep(false),loadKg:0,coupling:0,legMode:'stand2',owBack:'1',owArms:'1',owLegs:'2'});
    const b=kayit({trunk:70,neck:30,ua:100,la:30,wr:30,kn:45},{...hep(true),loadKg:30,coupling:3,legMode:'stand1',owBack:'4',owArms:'3',owLegs:'7'}), c=kayit({trunk:30,neck:15,ua:60,la:30,wr:30,kn:70},{...hep(false),loadKg:15,coupling:1,legMode:'stand2',owBack:'2',owArms:'2',owLegs:'5'});
    V=[durusModel(a,k),durusModel(b,k),durusModel(c,k)]; const g=durusModel(bos,k); ['sol','sag'].forEach(y=>g[y].forEach((r,i)=>r.forEach((h,q)=>{if(h.g)V[0][y][i][q]=h;})));
  }else{
    const F=FORMS[k], sak=F.fields; F.fields=sak.map(f=>k==='rosa'&&f.t==='sel'&&!/· /.test(f.o[0][1])?{...f,o:f.o.map(([o,l])=>[o,parseInt(o,10)+' · '+l])}:f); const dolu=u=>{const d={}; F.fields.filter(f=>f.id).forEach(f=>{d[f.id]=f.t==='chk'?u>0:f.t==='sel'?f.o[Math.min(u,f.o.length-1)][0]:f.def;}); return d;}; V=[0,1].map(u=>genelModel({type:k,task:acik,data:dolu(u),created:'2026-12-16T00:00:00Z'})); F.fields=sak;
    if(k==='rosa')V.forEach(M=>{const en=document.documentElement.lang==='en', i=M.sag.findIndex(r=>r[0].f==='nav'), blk=t=>[{t,s:10,f:'blk'}], sk=t=>[{t,s:9,f:'sk',b:1},{t:'0',s:1,h:'c',b:1,f:'sk'}];
      const tb=(ad,kose,T,sat,sut)=>[blk(ad),[{t:kose,s:2,f:'gr',b:1,k:1},...T[0].map((_,q)=>({t:String(q+sut),s:1,h:'c',b:1,f:'gr'}))],...T.map((x,y)=>[{t:String(y+sat),s:2,h:'c',b:1,f:'gr'},...x.map(v=>({t:String(v),s:1,h:'c'}))])];
      const L=en?['CHAIR · TABLE A','Height + depth \\ Armrest + back','Chair = Table A 0 + duration 0','SCREEN AND PHONE · TABLE B','Phone \\ Screen','Screen and phone (Table B)','MOUSE AND KEYBOARD · TABLE C','Mouse \\ Keyboard','Mouse and keyboard (Table C)','ROSA = highest of the three scores','5 or more: change the workstation or assess further']:['SANDALYE · TABLO A','Yükseklik + derinlik \\ Kolçak + sırt','Sandalye = Tablo A 0 + süre 0','EKRAN VE TELEFON · TABLO B','Telefon \\ Ekran','Ekran ve telefon (Tablo B)','FARE VE KLAVYE · TABLO C','Fare \\ Klavye','Fare ve klavye (Tablo C)','ROSA = üç skorun en büyüğü','5 ve üzeri: düzenle ya da ayrıntılı değerlendir'];
      M.sag.splice(i,99,...tb(L[0],L[1],ROSA_CHAIR,2,2),sk(L[2]),...tb(L[3],L[4],ROSA_B,0,0),sk(L[5]),...tb(L[6],L[7],ROSA_C,0,0),sk(L[8]),[{t:L[9],s:10,f:'nav',h:'c'}],[{t:en?'ROSA SCORE':'ROSA SKORU',s:6,b:1},{t:'',s:4,h:'c',b:1,f:'lv1'}],[{t:L[10],s:10,b:1}]);});
  }
  const M=V[0], say=/\d+([.,]\d+)?(?!\S*["'°])/g, bosluk=t=>t.replace(/ \d-\d-\d-\d$/,' ____').replace(/\s\d+([.,]\d+)?/g,' ____'); let grup=0, son=false, tab=null, ts=0;
  const pts=h=>/^[+\-−]?\d+$/.test(h.t||'')||h.t==='';
  ['sol','sag'].forEach(y=>{ son=false;
    M[y]=M[y].map((r0,i)=>{
      const r=r0.map((h,q)=>{const o=V.map(m=>m[y][i][q]), s=o.find(x=>!['on','sec'].includes(x.f))||o[0]; const t=(s.t??'').replace(/^● /,''); return s.g?{...s,f:['on','sec'].includes(s.f)?'':s.f}:{...s,t,b:s.f==='on'?false:s.b};});
      if(r.u==null&&r0.u)r.u=r0.u;
      const sil=h=>h.t.replace(/ · [^·]*\d+°$/,'').replace(/ · \d+([.,]\d+)? kg$/,' · ____ kg');
      if(r.length===1){ son=false; r[0].t=sil(r[0]); if(r[0].f==='nav')r[0].t=bosluk(r[0].t); const m=/(?:TABLO|TABLE) ([ABC])$/.exec(r[0].t); if(r[0].f!=='nav')tab=m&&m[1]; if('img' in r[0])r[0].img=null; return r;}
      if(r[0].f==='sk'){ son=false; return Object.assign([{...r[0],t:bosluk(r[0].t)},{...r[1],t:'',tok:'§t'+(++ts)}],{u:r.u});}
      if((r[1].f||'').startsWith('lv')){ son=false; r[0].t=r[0].t.replace(/ \d-\d-\d-\d$/,' ____'); return [r[0],{...r[1],f:'gir',t:'',tok:'§r'}];}
            if(r[0].f==='gr'&&r.length===2&&/^(Skor|Score)$/.test(r[1].t))tab=null;
      if(tab){ return Object.assign(r.map(h=>{const o={...h}; if(h.f!=='gr'&&/^\d+$/.test(h.t)&&!h.b)o.tok='§'+tab+h.t; return o;}),{u:r.u});}
      if(r[0].f==='gr'){ son=false; r[0].t=sil(r[0]); return r;}
      if(r.length===2&&!r[0].h&&pts(r[1])&&!r[0].f){ if(!son)grup++; son=true; const [x,p]=r, w=p.s, kut={t:'',s:1,f:'gir',h:'c',b:1,tok:`§m${grup}`}; return Object.assign(w>1?[x,kut,{...p,s:w-1}]:[{...x,s:x.s-1},kut,p],{u:r.u});}
      if(r[0].h==='c'&&!r[1].h&&/^\d+(–\d+)?$/.test(r[0].t))r[0]={...r[0],tok:'§d'+r[0].t};
      son=false; return r;});
  });
  M.bas=M.bas.map(([a,b,x])=>[a,'',x,'']); M.lok=''; return M;
};
window.formPdf=async(M,ad)=>{const pm=await loadPdf(); let o;
  for(const [y,b] of [...(M.genis?[[1.12,5.5],[1.12,4.5],[1.12,3.5],[1.05,3.5],[1.05,2.8],[1,2.2],[1,1.6]]:[]),[1,0],[.96,0],[.92,0],[.88,0]]){const D=modelPdfDoc({task:ad},[M],y,y); if(b)D.content.filter(c=>c.columns).forEach(c=>c.columns.forEach(t=>{t.layout={...t.layout,paddingTop:()=>b,paddingBottom:()=>b-.3};})); D.info.author='Yusuf Durak'; o=await new Promise((ok,no)=>{const r=pm.createPdf(D).getBase64(ok); if(r&&r.then)r.then(ok,no);}); if((atob(o).match(/\/Type\s*\/Page(?![a-z])/g)||[]).length===1)break;}
  return o;};
/* Excel: aynı form, formüllü. K = {k, en, sayfalar:[[ad, [[grup, satır],…] | null]], taban: base64 | null, adres} */
window.formXlsx=async K=>{
  const X=await loadExcel(), wb=new X.Workbook(), en=K.en; if(K.taban)await wb.xlsx.load(Uint8Array.from(atob(K.taban),c=>c.charCodeAt(0)).buffer); wb.creator='Yusuf Durak'; const eski=wb.worksheets.length;
  const renk=h=>({type:'pattern',pattern:'solid',bgColor:{argb:'FF'+h.slice(1).toUpperCase()},fgColor:{argb:'FF'+h.slice(1).toUpperCase()}});
  for(const [sayfa,isaretli] of K.sayfalar){
    const M=bosForm(K.k,sayfa), tt=t=>t.replace(/ · ____ kg$/,'').replace(/ ____/g,''), jet=x=>x.map(r=>Object.assign(r.map(h=>h.tok?{...h,t:h.tok}:h.t?{...h,t:tt(h.t)}:h),{u:r.u}));
    const ws=await addModelSheet(wb,{task:sayfa},{...M,sol:jet(M.sol),sag:jet(M.sag)}); ws.name=sayfa; ws.headerFooter.oddFooter='&L&7'+M.tam+'&R&7'+K.adres;
    const G={}, T={}, TB={}, D=[]; let R=null, kod=null; const h=(r,c)=>ws.getCell(r,c), ad=c=>'$'+c.address.replace(/\d+/,'')+'$'+c.row;
    ws.eachRow((row,rn)=>row.eachCell((c,cn)=>{ if(c.master!==c)return; const v=c.value; if(typeof v!=='string')return; if(/^(DURUŞ KODU|POSTURE CODE)$/.test(v))kod=c; if(v[0]!=='§')return; const x=v[1], a=v.slice(2);
      if(x==='m'){const p=h(rn,cn+1), m=p.value, i=p.numFmt&&p.numFmt.includes('+')||typeof m==='string'&&/^[+−-]/.test(m)||m<0, n=typeof m==='number'?m:+String(m).replace('−','-'); p.value=n; if(i)p.numFmt='+0;−0;0'; (G[a]=G[a]||[]).push({m:c,p,i,n}); c.value=null;}
      else if(x==='t'){T[a]=c; c.value=null;} else if(x==='r'){R=c; c.value=null;}
      else if(x==='d'){c.value=a; const q=a.split('–').map(Number); D.push([c,q[0],q[1]??q[0]]);}
      else if('ABC'.includes(x)){c.value=+a; const t=TB[x]=TB[x]||{r0:rn,c0:cn,r1:rn,c1:cn}; t.r1=Math.max(t.r1,rn); t.c1=Math.max(t.c1,cn);} }));
    // Grup: tek seçilecek satırlar (taban) ve +1/−1 ekleri
    const gr=n=>{const L=G[n], tek=L.some(x=>x.n===0)&&L.some(x=>x.n<0)?L:L.filter(x=>!x.i), al=(Q,k)=>ad(Q[0][k])+':'+ad(Q[Q.length-1][k]); return {tek:tek.length?`COUNTA(${al(tek,'m')})`:null,top:`SUMPRODUCT((${al(L,'m')}<>"")*${al(L,'p')})`};};
    const kes=(x,a,b)=>`MAX(${a},MIN(${b},${x}))`, ix=(t,r,c)=>`INDEX(${ad(h(TB[t].r0,TB[t].c0))}:${ad(h(TB[t].r1,TB[t].c1))},${r},${c})`, tn=Object.keys(G).map(gr).map(x=>x.tek).filter(Boolean);
    const bolum=(t,g,a,b)=>{const q=gr(g); T[t].value={formula:`IF(${q.tek}=1,${kes(q.top,a,b)},"")`};}, S=t=>ad(T[t]), ok=(L,f)=>({formula:`IF(AND(${L.map(x=>typeof x==='number'?`ISNUMBER(${S(x)})`:gr(x).tek+'=1').join(',')}),${f},"")`}), g=n=>gr(n).top;
    const vurgu=[]; let sonuc;   // vurgu: [tablo, satır, sütun] seçilen tablo hücresi sarı
    if(K.k==='reba'){
      [[1,1,1,5],[2,2,1,3],[3,3,1,4],[5,5,1,6],[6,6,1,2],[7,7,1,3]].forEach(x=>bolum(...x));
      const A=[S(1),`(${S(2)}-1)*4+${S(3)}`], B=[S(5),`(${S(6)}-1)*3+${S(7)}`]; T[4].value=ok([1,2,3,'4'],ix('A',...A)+'+'+g(4)); T[8].value=ok([5,6,7,'8'],ix('B',...B)+'+'+g(8)); T[9].value={formula:g(9)};
      const C=[`MIN(12,${S(4)})`,`MIN(12,${S(8)})`]; sonuc=ix('C',...C)+'+'+S(9); vurgu.push(['A',...A],['B',...B],['C',...C]);
    }else if(K.k==='rula'){
      [[1,1,1,6],[2,2,1,3],[3,3,1,4],[5,5,1,6],[6,6,1,6]].forEach(x=>bolum(...x));
      const A=[`(${S(1)}-1)*3+${S(2)}`,`(${S(3)}-1)*2+${g(4)}`], B=[S(5),`(${S(6)}-1)*2+${g(7)}`]; T[4].value=ok([1,2,3,'4','9'],ix('A',...A)+`+${g(8)}+${g(9)}`); T[7].value=ok([5,6,'7','9'],ix('B',...B)+`+${g(8)}+${g(9)}`);
      const C=[`MIN(8,${S(4)})`,`MIN(7,${S(7)})`]; sonuc=ix('C',...C); vurgu.push(['A',...A],['B',...B],['C',...C]);
    }else if(K.k==='owas'){
      sonuc=`INDEX(${en?'Tables':'Tablolar'}!$B$3:$V$14,(${g(1)}-1)*3+${g(2)},(${g(3)}-1)*3+${g(4)})`; kod.value={formula:`"${kod.value} "&IF(SUM(${tn.map(x=>`--(${x}<>1)`).join(',')})=0,${[1,2,3,4].map(g).join('&"-"&')},"")`};
    }else if(K.k==='rosa'){
      const A=[kes(g(1)+'+'+g(2),2,8)+'-1',kes(g(3)+'+'+g(4),2,9)+'-1'], B=[kes(g(8)+'+'+g(9),0,6)+'+1',kes(g(6)+'+'+g(7),0,7)+'+1'], C=[kes(g(10)+'+'+g(11),0,7)+'+1',kes(g(12)+'+'+g(13),0,7)+'+1'];
      T[1].value=ok(['1','2','3','4','5'],kes(ix('A',...A)+'+'+g(5),1,10)); T[2].value=ok(['6','7','8','9'],ix('B',...B)); T[3].value=ok(['10','11','12','13'],ix('C',...C)); sonuc=`MAX(${S(1)},${S(2)},${S(3)})`; vurgu.push(['A',...A,S(1)],['B',...B,S(2)],['C',...C,S(3)]);
    }
    const eks=`SUM(${tn.map(x=>`--(${x}<>1)`).join(',')})`; R.value={formula:`IF(${eks}=0,${sonuc},IF(${eks}=${tn.length},"","${en?'to mark: ':'işaretlenecek: '}"&${eks}))`}; R.alignment={...R.alignment,horizontal:'center',vertical:'middle'}; R.font={...R.font,bold:true,size:12};
    const RA=ad(R), cf=(ref,f,st)=>ws.addConditionalFormatting({ref,rules:[{type:'expression',priority:1,formulae:[f],style:st}]}), alan=(r0,c0,r1,c1)=>h(r0,c0).address+':'+h(r1,c1).address;
    vurgu.forEach(([t,r,c,var_])=>{const q=TB[t]; cf(alan(q.r0,q.c0,q.r1,q.c1),`AND(ISNUMBER(${var_||RA}),ROW()-${q.r0-1}=${r},COLUMN()-${q.c0-1}=${c})`,{fill:renk('#ffd84d'),font:{bold:true}});});
    const duz={reba:[[1,1,0],[2,3,1],[4,7,2],[8,10,3],[11,99,4]],rula:[[1,2,1],[3,4,2],[5,6,3],[7,7,4]],owas:[[1,1,1],[2,2,2],[3,3,3],[4,4,4]],rosa:[[1,2,1],[3,4,2],[5,7,3],[8,10,4]]}[K.k];
    duz.forEach(([a,b,l])=>cf(R.address,`AND(ISNUMBER(${RA}),${RA}>=${a},${RA}<=${b})`,{fill:renk(LV[l]),font:{bold:true,color:{argb:'FFFFFFFF'}}}));
    const solS=M.LW.length; D.forEach(([c,a,b])=>cf(alan(c.row,c.col,c.row,M.LW.length+1+M.RW.length),`AND(ISNUMBER(${RA}),${RA}>=${a},${RA}<=${b})`,{fill:renk('#cfe9e2'),font:{bold:true}}));
    Object.values(G).flat().forEach(({m,p})=>{ m.dataValidation={type:'list',allowBlank:true,formulae:['"●"'],showErrorMessage:false}; m.alignment={horizontal:'center',vertical:'middle'}; const c0=m.col>solS?solS+2:1; cf(alan(m.row,c0,m.row,p.col),`$${m.address}<>""`,{fill:renk('#cfe9e2'),font:{bold:true}}); });
    (isaretli||[]).forEach(([n,i])=>{G[n][i].m.value='●';}); if(isaretli)ws.getCell(5,1+[...Array(solS)].findIndex((_,i)=>ws.getCell(5,i+1).master.col>1)).value=K.is;
    const bosluk=8; ws.mergeCells(bosluk-1,1,bosluk-1,solS+1+M.RW.length); const u=ws.getCell(bosluk-1,1); u.value=en?'Put a ● in the yellow boxes (pick from the list or type x). Scores, table cells and the risk level fill in by themselves.':'Sarı kutulara ● koy (listeden seç ya da x yaz). Skorlar, tablo hücreleri ve risk derecesi kendiliğinden gelir.'; u.font={name:'Calibri',size:9,italic:true}; u.alignment={horizontal:'center',vertical:'middle'}; ws.getRow(bosluk-1).height=16;
    ws.views=[{showGridLines:false}];
  }
  if(eski){const y=wb.worksheets.slice(eski), e=wb.worksheets.slice(0,eski); [...y,...e].forEach((w,i)=>{w.orderNo=i;});}
  const b=new Uint8Array(await wb.xlsx.writeBuffer()); let o=''; for(let i=0;i<b.length;i+=8192)o+=String.fromCharCode(...b.subarray(i,i+8192)); return btoa(o);
};
