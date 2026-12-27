"""Eşitlik testi için tohumlu rastgele CSV üretir (ice-aktarma.mjs ile ice_aktarma.py aynı girdide aynı sonucu vermeli).
Kullanım: python3 esitlik_uret.py <adet> <tohum> > vakalar.json   (test_ice_aktarma.py doğrudan uret() çağırır)
Her vaka: {'no', 'tur', 'hex' ya da 'metin', 'secenekler', 'ayrac', 'beklenen'?}. 'saglam' türü düzgün başlıklı, tek ayraçlı,
kusursuz dosyadır; 'beklenen' üreticinin yazdığı hücrelerdir (okuyan koddan gelmez) ve hakem olarak kullanılır."""
import json
import random
import sys

AD = ['Ayşe Işık', 'Ali Veli', 'Çağrı Öztürk', 'Şule Güneş', 'İbrahim Iğdır', 'Bora Lojistik', 'Yıldız Ev', 'Ümit Kılıç', 'Gül Ağaoğlu']
SEHIR = ['İstanbul', 'İzmir', 'Çorum', 'Iğdır', 'Şanlıurfa', 'Muğla', 'Düzce', 'Kütahya']
BASLIK = ['Sipariş No', 'Müşteri', 'Tarih', 'Adet', 'Tutar', 'Şehir', 'Açıklama', 'Kod', 'Depo', 'Birim Fiyat', 'Not', 'Ülke']
KIRIL = ['Заказ', 'Клиент', 'Москва', 'Склад', 'Количество', 'Сумма']


def _sayi(r, tr):
    n = r.choice([r.randint(0, 99), r.randint(100, 99999), r.randint(100000, 9999999)])
    kesir = r.choice(['', '', f'{r.randint(0, 99):02d}', f'{r.randint(0, 9)}'])
    tam = f'{n:,}'.replace(',', '.' if tr else ',') if r.random() < 0.5 else str(n)
    return tam + ((',' if tr else '.') + kesir if kesir else '')


def _hucre(r, tur, ayrac, tr):
    if tur == 'sayi':
        return _sayi(r, tr)
    if tur == 'tam':
        return str(r.randint(0, 5000))
    if tur == 'tarih':
        g, a, y = r.randint(1, 28), r.randint(1, 12), r.randint(2019, 2026)
        return r.choice([f'{g:02d}.{a:02d}.{y}', f'{y}-{a:02d}-{g:02d}', f'{g}/{a}/{y}'])
    if tur == 'kod':
        return r.choice(['00', 'K', 'TR-', '']) + str(r.randint(1, 99999)).zfill(r.choice([1, 5]))
    if tur == 'ad':
        return r.choice(AD)
    if tur == 'sehir':
        return r.choice(SEHIR)
    if tur == 'ayracli':     # hücre içinde ayraç (tırnaklanmalı)
        return r.choice(AD) + ayrac + ' ' + r.choice(SEHIR)
    if tur == 'virgullu':
        return r.choice(SEHIR) + ', ' + r.choice(['Cad. No 3', 'Kat 1', 'Türkiye'])
    if tur == 'cok':         # çok satırlı hücre
        return r.choice(AD) + r.choice(['\n', '\r\n']) + r.choice(SEHIR) + (ayrac + 'x' if r.random() < 0.3 else '')
    if tur == 'tirnakli':
        return 'Vana "DN' + str(r.randint(10, 90)) + '"'
    if tur == 'inc':
        return str(r.randint(1, 24)) + '" boru'
    return ''


def _yaz(h, ayrac, hep=False):
    if hep or ayrac in h or '"' in h[:1] or '\n' in h or '\r' in h or ('"' in h and h.endswith('"')):
        return '"' + h.replace('"', '""') + '"'
    return h


def _kodla(r, metin, kodlama):
    if kodlama == 'metin':
        return {'metin': metin}
    if kodlama == 'utf-8':
        b = metin.encode('utf-8')
    elif kodlama == 'utf-8-bom':
        b = b'\xef\xbb\xbf' + metin.encode('utf-8')
    elif kodlama == 'utf-16le':
        b = b'\xff\xfe' + metin.encode('utf-16-le')
    elif kodlama == 'utf-16be':
        b = b'\xfe\xff' + metin.encode('utf-16-be')
    elif kodlama == 'windows-1254':
        b = metin.encode('cp1254', errors='replace')
    elif kodlama == 'cp1251':
        b = metin.encode('cp1251', errors='replace')
    elif kodlama == 'cp857':
        b = metin.encode('cp857', errors='replace')
    else:                    # utf8-bozuk: bir çok baytlı harfin son baytı düşmüş
        b = bytearray(metin.encode('utf-8'))
        yerler = [i for i in range(len(b) - 1) if b[i] >= 0xC2 and b[i + 1] >= 0x80]
        if yerler:
            del b[r.choice(yerler) + 1]
        b = bytes(b)
    return {'hex': b.hex()}


def _vaka(r, no):
    saglam = r.random() < 0.3
    ayrac = r.choice([';', ';', ',', '\t', '|'])
    tr = r.random() < 0.6
    sutun = r.randint(2 if saglam else 1, 8)
    satir = r.randint(1 if saglam else 0, 40)
    turler = ['sayi', 'tam', 'tarih', 'kod', 'ad', 'sehir', 'ayracli', 'virgullu', 'cok', 'tirnakli', 'inc', 'bos']
    sut = [r.choice(turler) for _ in range(sutun)]
    if saglam:
        if all(t in ('sayi', 'tam', 'tarih', 'bos') for t in sut):
            sut[0] = 'ad'
        if sut[-1] == 'bos':
            sut[-1] = 'sehir'    # son sütun hep boşsa başlığın genişliği veriyle tutmaz
    bas = r.sample(BASLIK, sutun)
    govde = [[_hucre(r, t, ayrac, tr) for t in sut] for _ in range(satir)]
    if saglam:
        for g in govde:          # tamamı boş satır "boş satır" diye atlanır; sağlam dosyada olmasın
            if not any(g):
                g[0] = 'x'
    etiket, kusur = ['saglam'] if saglam else [], []
    hep = r.random() < 0.2
    satirlar = [ayrac.join(_yaz(h, ayrac, hep) for h in s) for s in [bas] + govde]
    veri_bas = 1
    if not saglam:
        if r.random() < 0.15:    # başlıksız
            satirlar, veri_bas = satirlar[1:], 0
            kusur.append('basliksiz')
        elif r.random() < 0.1:   # başlığın sonunda boş hücre
            satirlar[0] += ayrac * r.randint(1, 2)
            kusur.append('bos-baslik')
        for i in range(veri_bas, len(satirlar)):
            z = r.random()
            if z < 0.05:         # fazla alan: tırnaksız ayraç
                satirlar[i] += ayrac + r.choice(['fazla', 'No 3', '7'])
                kusur.append('fazla')
            elif z < 0.09 and sutun > 1:   # eksik alan
                satirlar[i] = ayrac.join(satirlar[i].split(ayrac)[:-1])
                kusur.append('eksik')
            elif z < 0.11:       # yanlış yerde tırnak
                satirlar[i] = '"' + satirlar[i]
                kusur.append('tirnak')
            elif z < 0.13:
                satirlar[i] = ''
                kusur.append('bos-satir')
        if r.random() < 0.15:    # boş son hücrelerin ayracı yazılmamış (2.0.0: doldurulur)
            satirlar = [x if i < veri_bas else x.rstrip(ayrac) for i, x in enumerate(satirlar)]
            kusur.append('son-ayrac-yok')
        if r.random() < 0.08 and len(satirlar) > 2:   # satırların çoğu fazla alanlı
            for i in range(veri_bas, len(satirlar)):
                if r.random() < 0.7:
                    satirlar[i] += ayrac + 'Kat 1'
            kusur.append('cogu-fazla')
        if r.random() < 0.06:
            satirlar.append('"kapanmayan' + ayrac + 'x')
            kusur.append('kapanmayan')
        ust = []
        for _ in range(r.choice([0, 0, 0, 1, 2, 3])):
            ust.append(r.choice(['Yıldız Ev & Yaşam, Kasım 2026 sipariş raporu', 'Rapor: Ocak', '', 'Tarih: 27.12.2026', 'Depo; Çorum, Merkez']))
        if ust:
            kusur.append('ust')
        alt = []
        if r.random() < 0.2:
            alt = [r.choice(['Rapor sonu, %d satır' % satir, 'Toplam', '* tutarlar KDV hariç, TL'])]
            kusur.append('alt')
        satirlar = ust + satirlar + alt
    son = r.choice(['\n', '\r\n', '\r\n', '\r']) if not saglam else r.choice(['\n', '\r\n'])
    metin = son.join(satirlar) + (son if r.random() < 0.8 else '')
    if not saglam and r.random() < 0.03:
        metin = 'sep=' + ayrac + son + metin
    if saglam:
        kodlama = r.choice(['metin', 'utf-8', 'utf-8-bom', 'utf-16le', 'utf-16be', 'windows-1254'])
    else:
        kodlama = r.choice(['metin', 'utf-8', 'utf-8', 'utf-8-bom', 'utf-16le', 'utf-16be', 'windows-1254', 'windows-1254',
                            'cp1251', 'cp857', 'utf8-bozuk'])
        if kodlama == 'cp1251':
            metin = metin.replace(r.choice(AD), ' '.join(r.sample(KIRIL, 2)))
    secenekler = {}
    if r.random() < 0.15:
        secenekler['ayrac'] = ayrac
    if r.random() < 0.15:
        secenekler['alanlar'] = {'siparis': ['Sipariş No'], 'tutar': ['Tutar', 'Toplam'], 'sehir': ['Şehir', 'İl']}
    z = r.random()
    if z < 0.1 and not saglam:
        secenekler['baslikVar'] = z < 0.03
    v = {'no': no, 'tur': etiket + sorted(set(kusur)), 'kodlama': kodlama, 'ayrac': ayrac, 'secenekler': secenekler}
    v.update(_kodla(r, metin, kodlama))
    if saglam:
        v['beklenen'] = {'basliklar': bas, 'satirlar': govde}
    return v


def uret(adet=2000, tohum=20261227):
    r = random.Random(tohum)
    return [_vaka(r, i) for i in range(adet)]


if __name__ == '__main__':
    json.dump(uret(int(sys.argv[1]) if len(sys.argv) > 1 else 2000, int(sys.argv[2]) if len(sys.argv) > 2 else 20261227),
              sys.stdout, ensure_ascii=False)
