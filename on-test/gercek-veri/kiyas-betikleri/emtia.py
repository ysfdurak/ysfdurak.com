import openpyxl,json
w=openpyxl.load_workbook('/home/claude/gercek/d/wb_aylik.xlsx',read_only=True,data_only=True); s=w['Monthly Prices']; R=list(s.iter_rows(values_only=True))
h=next(i for i,r in enumerate(R) if r[0] is None and r[1] and 'Crude' in str(r[1])); H=R[h]; U=R[h+1]; D=[r for r in R[h+2:] if r[0] and 'M' in str(r[0])]
json.dump({'ad':[x for x in H[1:] if x],'birim':list(U[1:]),'ay':[r[0] for r in D],'v':[[ (x if isinstance(x,(int,float)) else None) for x in r[1:]] for r in D]},open('/tmp/emtia.json','w')); print(len(H),len(D),D[-1][0])
