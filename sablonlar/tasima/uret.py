"""Adres taşıma betiğini (tasima.js) depolara yazar.
Kullanım: python3 uret.py <depoların bulunduğu klasör> [--yonlendir]
--yonlendir yoksa eski adres yönlendirmesi kapalı yazılır (yeni adres canlıda doğrulanmadan açılmaz)."""
import json, pathlib, sys
BURASI = pathlib.Path(__file__).resolve().parent
KOK = pathlib.Path(sys.argv[1]); ACIK = '--yonlendir' in sys.argv
UYG = {'kesit-sql': 'sql', 'kesit-powerbi': 'powerbi', 'kesit-python': 'python', 'kesit-istatistik': 'istatistik', 'kesit-excel': 'excel'}
P = lambda ad, *dolu: {'ad': ad, **({'dolu': list(dolu)} if dolu else {})}
DOLU = ('done', 'ex', 'days', 'drafts', 'bank', 'exams', 'ar', 'iv', 'arena')  # hepsi boşsa kayıt yeni açılmış sayılır
KESIT = {
    'yeni': 'https://kesit.ysfdurak.com', 'yonlendir': ACIK,
    # Eski köken başka projelerle ortaktı; merkez yalnız kendi yollarını yönlendirir.
    'yollar': [[f'/{r}/', f'/{y}/'] for r, y in UYG.items()] + [['/', '/']],
    'anahtar': [r'^kesit[._-]', r'^(sqlpatika|pbipatika|pythonpatika)\.'],
    'ilerleme': {
        'sqlpatika.v1': P('Kesit SQL', *DOLU), 'pbipatika.v1': P('Kesit Power BI', *DOLU),
        'pythonpatika.v1': P('Kesit Python', *DOLU), 'kesit-excel-v1': P('Kesit Excel', 'dersler'),
        'kesit-stat-v1': P('Kesit İstatistik'), 'kesit-stat-business-v6': P('Kesit İstatistik'),
        'kesit-stat-learning-v5': P('Kesit İstatistik'), 'kesit-istatistik-v10': P('Kesit İstatistik'), 'kesit-stat-v9': P('Kesit İstatistik'),
        'kesit.vaka.depo': P('Depo vakası')},
    'ozet': {'kesit.ozet.sql': 'Kesit SQL', 'kesit.ozet.pbi': 'Kesit Power BI', 'kesit.ozet.python': 'Kesit Python',
             'kesit.ozet.istatistik': 'Kesit İstatistik', 'kesit.ozet.excel': 'Kesit Excel', 'kesit.vaka.depo.csv': 'Depo vakası'}}
KIV = {
    'yeni': 'https://kivilcim.ysfdurak.com', 'yonlendir': ACIK, 'ingilizce': True,
    'yollar': [['/kivilcim-zihin-oyunlari/', '/']], 'anahtar': ['^kivilcim-v1$', '^dil$'],
    'ilerleme': {'kivilcim-v1': P('Kıvılcım', 'history', 'favorites', 'custom')}, 'ozet': {}}
S = (BURASI / 'tasima.sablon.js').read_text('utf-8')
def yaz(a, eski, *yollar):
    m = S.replace('__ESKI__', eski).replace('__YENI__', a['yeni']).replace('__AYAR__', json.dumps(a, ensure_ascii=False))
    for y in yollar:
        if (KOK / y).parent.is_dir(): (KOK / y).write_text(m, 'utf-8'); print(y)
yaz(KIV, 'ysfdurak.github.io/kivilcim-zihin-oyunlari', 'kivilcim-zihin-oyunlari/tasima.js')
yaz(KESIT, 'ysfdurak.github.io (Kesit)', 'ysfdurak.github.io/tasima.js', *[f'{r}/tasima.js' for r in UYG],
    'kesit-istatistik/docs/tasima.js', 'kesit-excel/docs/tasima.js',
    # Kesit SQL, Power BI ve Python'un main dalı kaynak dalından üretilir; kaynak kopyaları da aynı olmalı.
    'kesit-sql-k/tasima.js', 'kesit-powerbi-k/app/build/gh/static/tasima.js', 'kesit-python-k/kaynak/gh/static/tasima.js')
