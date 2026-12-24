import openpyxl,random,json,datetime as dt
from openpyxl.styles import Font
O='agir/'; exp=[]
D={'tr':dict(dep=['Gebze','Tuzla','Bursa','İzmir','Ankara','Çorlu'],kat=['Üst Giyim','Alt Giyim','Ayakkabı','Çanta'],h=['Depo','Ürün Kodu','Ürün Adı','Kategori','Son Sayım'],g=['Şubat 2026','Mart 2026'],s=['Miktar','Birim Fiyat','Tutar'],ek='Sorumlu',top='Ara Toplam',gt='GENEL TOPLAM',not_='Not: Kaynak depo sistemidir.',tit='Depo Stok Değer Raporu',ad=['Gömlek','Pantolon','Kazak','Bot','Şapka','Mont'],rk=['Mavi','Siyah','Kırmızı','Yeşil']),
   'en':dict(dep=['Leeds','Bristol','Cardiff','Glasgow','Derby','York'],kat=['Tops','Bottoms','Footwear','Bags'],h=['Warehouse','Item Code','Item Name','Category','Last Count'],g=['February 2026','March 2026'],s=['Quantity','Unit Price','Amount'],ek='Owner',top='Subtotal',gt='Grand Total',not_='Note: source is the warehouse system.',tit='Warehouse stock value report',ad=['Shirt','Trousers','Jumper','Boot','Hat','Coat'],rk=['Blue','Black','Red','Green'])}
def sayi(x,dil,metin):
    if not metin or x is None: return x
    s=f'{x:,.2f}' if isinstance(x,float) else f'{x:,}'
    return s.replace(',','X').replace('.',',').replace('X','.') if dil=='tr' else s
def yaz(f,dil,rows,g,L,o):
    w=openpyxl.Workbook(); s=w.active; s.title=g
    if o['kapak']: k=w.create_sheet('Kapak' if dil=='tr' else 'Cover',0); k['A1']=L['tit']
    for i in range(o['ust']): s.append([L['tit']] if i==0 else ([f'Rapor tarihi: 15.03.2026'] if dil=='tr' and i==1 else []))
    h=list(L['h']); val=[f'{g} {x}' if o['tek'] else x for x in L['s']]
    ekler=[L['ek']] if o['ek'] else []
    if o['iki']:
        r=s.max_row+1 if o['ust'] else 1
        for i,x in enumerate(h,1): s.cell(r,i,x); s.merge_cells(start_row=r,end_row=r+1,start_column=i,end_column=i)
        s.cell(r,6,g); s.merge_cells(start_row=r,end_row=r,start_column=6,end_column=8)
        for i,x in enumerate(L['s'],6): s.cell(r+1,i,x)
        if ekler: s.cell(r,9,L['ek']); s.merge_cells(start_row=r,end_row=r+1,start_column=9,end_column=9)
    else: s.append(h+val+ekler)
    def satir(r):
        d=r[4]; 
        if o['tarihmetin']: d=d.strftime('%d.%m.%Y') if dil=='tr' else d.isoformat()
        return [r[0],r[1],r[2],r[3],d,sayi(r[5],dil,o['metin']),sayi(r[6],dil,o['metin']),sayi(r[7],dil,o['metin'])]+(['A. Y.'] if ekler else [])
    if o['bolum']:
        for dep in L['dep']:
            R=[r for r in rows if r[0]==dep]
            for r in R: s.append(satir(r))
            s.append([f"{dep} {L['top'] if dil=='en' else 'Toplam'}" if o['bolum']==2 else L['top'],None,None,None,None,sum(r[5] for r in R),None,round(sum(r[7] for r in R),2)]); 
            if o['bolum']==2: s.append([])
    else:
        for r in rows: s.append(satir(r))
    s.append([L['gt'],None,None,None,None,sum(r[5] for r in rows),None,round(sum(r[7] for r in rows),2)]); s.append([]); s.append([L['not_']])
    w.save(f)
for dil in D:
    L=D[dil]
    for seed in range(1,61):
        rd=random.Random(dil+str(seed)); P=[]
        for i in range(rd.choice([12,40,150])): P.append((f"{rd.choice('ABKM')}{1000+i*7}" if seed%3 else 1000+i*7, f"{rd.choice(L['ad'])} {rd.choice(L['rk'])}",rd.choice(L['kat']),round(rd.uniform(40,2500),2)))
        A=[]
        for dep in L['dep']:
            for k,a,c,f in P:
                if rd.random()<.7: q=rd.randint(1,4000); A.append([dep,k,a,c,dt.date(2026,2,rd.randint(1,28)),q,f,round(q*f,2)])
        zam=rd.uniform(.05,.6); B=[]; ch=rem=add=0; var={(r[0],r[1]) for r in A}
        for r in A:
            if rd.random()<.2: rem+=1; continue
            n=list(r)
            if rd.random()<.9: n[6]=round(n[6]*(1+zam),2)
            if rd.random()<.7: n[5]=rd.randint(1,4000); n[4]=dt.date(2026,3,rd.randint(1,15))
            n[7]=round(n[5]*n[6],2)
            if n!=r: ch+=1
            B.append(n)
        for dep in L['dep']:
            for i in range(max(2,len(P)//5)):
                q=rd.randint(1,4000); f=round(rd.uniform(40,2500),2); k=f'Z{5000+i}' if seed%3 else 9000+i; B.append([dep,k,f"{rd.choice(L['ad'])} {rd.choice(L['rk'])}",rd.choice(L['kat']),dt.date(2026,3,10),q,f,round(q*f,2)]); add+=1
        if rd.random()<.6: rd.shuffle(B)
        iki=seed%2==0
        oa=dict(kapak=0,ust=rd.choice([0,2,4]),iki=iki,tek=True,ek=0,tarihmetin=0,bolum=rd.choice([0,1,2]),metin=0)
        ob=dict(kapak=rd.randint(0,1),ust=rd.choice([0,3,6]),iki=iki,tek=True,ek=rd.randint(0,1),tarihmetin=rd.randint(0,1),bolum=rd.choice([0,1,2]),metin=rd.randint(0,1))
        ad=f'karma_{dil}_{seed}'; yaz(O+ad+'_a.xlsx',dil,A,L['g'][0],L,oa); yaz(O+ad+'_b.xlsx',dil,B,L['g'][1],L,ob)
        exp.append(dict(ad=ad,dil=dil,c=ch,a=add,r=rem,n=len(A),eski=round(sum(r[7] for r in A),2),yeni=round(sum(r[7] for r in B),2),o=[oa,ob]))
json.dump(exp,open(O+'beklenen.json','w'),ensure_ascii=False); print(len(exp))
