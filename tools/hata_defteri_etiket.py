#!/usr/bin/env python3
"""Hata defteri etiketleri: her kaydın başlığının hemen altındaki tek satır.

    **Etiket:** proje=pusula-is-takip · tarih=2026-12-17 · ciddiyet=yuksek · bulan=kor-test-saha · uygulanir=vps, mcp

Neden (18 Aralık 2026): defter 434 kayıtlık serbest metindi. Proje başına ön kontrolde ("bu kurallardan hangisi bu
projeye uygulanır?") ve test verimliliği analizinde ("hangi göz hangi hatayı yakalıyor?") süzülemiyordu. "Nasıl
yakalandı" aynı kaynak için dört farklı yazımla geçiyordu: defterin kendisi "serbest metin analizi öldürür" hatasını
yapıyordu.

Bu modül alanları ve izinli değerleri tanımlar; denetim `hata-defteri-kontrol.py`, dizin `hata-defteri-dizin.py`,
geçmiş kayıtların ilk doldurulması `hata-defteri-etiketle.py` kullanır.
"""
import json
import os
import re

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFTER = os.path.join(KOK, 'docs', 'ogrenme', 'kitapcik', 'hata-defteri.md')
DIZIN = os.path.join(KOK, 'docs', 'ogrenme', 'kitapcik', 'hata-defteri.json')
# Yeni kayıtlar (23 Aralık 2026): her kayıt kendi dosyasında. Paralel oturumlar tek dosyanın sonuna yazınca her birleşmede
# çakışıyordu; ysfdurak.com#577 aynı gece tekrar tekrar ana dalın gerisine düştü. DEFTER arşivdir, yeni kayıt almaz.
KAYIT_KLASORU = os.path.join(KOK, 'docs', 'ogrenme', 'kitapcik', 'hata-defteri')
ARSIV_SON = '2026-12-26'   # açık dallar için geçiş payı: bundan sonraki tarihli kayıt arşive yazılamaz
BOLUM_SATIRI = re.compile(r'^<!-- bolum: (.+?) -->\n')
DOSYA_ADI = re.compile(r'^\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md$')
ENVANTER = os.path.join(KOK, 'araclar', 'portfoy', 'envanter.json')

ALANLAR = ['proje', 'tarih', 'ciddiyet', 'bulan', 'uygulanir']
CIDDIYET = ['kritik', 'yuksek', 'orta', 'dusuk', 'belirsiz']
BULAN = ['kor-test-saha', 'kor-test-yeni-kullanici', 'tamamlama', 'on-kontrol', 'cok-gozlu-tarama', 'hoyrat-test', 'yontem-denetimi',
         'ci-test', 'yuk-testi', 'ajan', 'guvenlik-taramasi', 'canli-izleme', 'kullanici', 'claude',
         'yetki-testi', 'kotu-niyet-testi', 'alan-uzmani', 'mcp-turu', 'belirsiz']  # yetki/kötü niyet/alan uzmanı: 19 Aralık 2026 tur 2 gözleri; mcp-turu: ön test 4c
UYGULANIR = ['hepsi', 'vps', 'worker', 'statik', 'masaustu', 'mcp', 'claude-ortami']
# Depo adı olmayan iki proje değeri: bütün depoların ortak altyapısı (ysfdurak.com araçları, şablonlar) ve Claude'un ortamı.
EK_PROJE = ['ortak', 'claude-ortami']

SATIR = re.compile(r'^\*\*Etiket:\*\*\s*(.*)$')
# tarih: hatanın görüldüğü gün. "belirsiz" yalnız defter açılırken (5 Aralık 2026) toplu yazılan, metninde tarih
# olmayan eski kayıtlar için; yeni kayıt her zaman tarihle girer (denetim yeni kayıtta belirsiz tarihi reddetmez ama
# dizin hepsini ayrı sayar).
TARIH = re.compile(r'^(\d{4}-\d{2}-\d{2}|belirsiz)$')


def bolumler():
    with open(DEFTER, encoding='utf-8') as f:
        return re.findall(r'^## (.+)$', f.read(), re.M)


def kayit_dosyalari(klasor=KAYIT_KLASORU):
    """[(dosya adı, metin)], dosya adına göre sıralı (ad tarihle başlar)."""
    if not os.path.isdir(klasor):
        return []
    sonuc = []
    for ad in sorted(os.listdir(klasor)):
        if ad.endswith('.md') and ad != 'README.md':
            with open(os.path.join(klasor, ad), encoding='utf-8') as f:
                sonuc.append((ad, f.read()))
    return sonuc


def defter_metni(klasor=KAYIT_KLASORU):
    """Arşiv + ayrı dosyalar, tek metin. Yeni kayıtlar sona eklenir ki eski soru kimlikleri kaymasın."""
    with open(DEFTER, encoding='utf-8') as f:
        metin = f.read().rstrip('\n') + '\n'
    for _, m in kayit_dosyalari(klasor):
        b = BOLUM_SATIRI.match(m)
        metin += f'\n## {b.group(1) if b else "Bölümsüz"}\n\n' + BOLUM_SATIRI.sub('', m).strip('\n') + '\n'
    return metin


def denetle_dosyalar(klasor=KAYIT_KLASORU, gecerli_bolum=None):
    """Ayrı dosyaların biçimi: ad, bölüm satırı, dosyada tek kayıt."""
    h, gecerli_bolum = [], gecerli_bolum if gecerli_bolum is not None else bolumler()
    for ad, m in kayit_dosyalari(klasor):
        if not DOSYA_ADI.match(ad):
            h.append(f'{ad}: dosya adı YYYY-AA-GG-kisa-ad.md olmalı (küçük harf, rakam, tire)')
        b = BOLUM_SATIRI.match(m)
        if not b or b.group(1) not in gecerli_bolum:
            h.append(f'{ad}: ilk satır <!-- bolum: ... --> olmalı; bölümler: {", ".join(gecerli_bolum)}')
        if len(re.findall(r'^### ', m, re.M)) != 1:
            h.append(f'{ad}: dosyada tek kayıt (### başlık) olmalı')
    return h


def projeler():
    with open(ENVANTER, encoding='utf-8') as f:
        return sorted(json.load(f)['depolar']) + EK_PROJE


def turdes_listesi(uygulanir, haric=(), taranan=False, depolar=None):
    """Sayım listesi: etiketteki kapsama göre bakılması gereken depolar. Beklenen liste elle değil envanterden gelir.
    Uygulaması olmayan depo (profil sayfası, arşiv, liste) sayılmaz. taranan=True: tara.py'nin baktıkları düşülür,
    yalnız taramadan muaf (gizli) depolar kalır."""
    if depolar is None:
        with open(ENVANTER, encoding='utf-8') as f:
            depolar = json.load(f)['depolar']
    sonuc = []
    for ad, b in depolar.items():
        surum = b.get('surumler') or []
        if 'belge' in b.get('tur', []) or all('uygulama yok' in str(x) for x in surum) or taranan and 'guvenlik' not in b.get('muaf', {}):
            continue
        ozellik = set(b.get('tur', [])) | ({'mcp'} if any('mcp' in str(x).lower() for x in surum) else set())
        if ad not in haric and ('hepsi' in uygulanir or ozellik & set(uygulanir)):
            sonuc.append(ad)
    return sonuc


def coz(metin):
    """'a=b · c=d, e' → {'a': 'b', 'c': ['d', 'e']}; proje ve uygulanir liste, diğerleri tek değer."""
    sonuc = {}
    for parca in metin.split(' · '):
        anahtar, _, deger = parca.partition('=')
        anahtar = anahtar.strip()
        degerler = [x.strip() for x in deger.split(',') if x.strip()]
        sonuc[anahtar] = degerler if anahtar in ('proje', 'uygulanir') else (degerler[0] if len(degerler) == 1 else deger.strip())
    return sonuc


def yaz(etiket):
    parca = []
    for a in ALANLAR:
        d = etiket[a]
        parca.append(f'{a}={", ".join(d) if isinstance(d, list) else d}')
    return '**Etiket:** ' + ' · '.join(parca)


def denetle_etiket(baslik, parca, gecerli_proje):
    """Kaydın (### sonrası metin) etiket satırını denetler; hata listesi döner."""
    satirlar = parca.split('\n')
    ilk = next((s for s in satirlar[1:] if s.strip()), '')
    m = SATIR.match(ilk)
    if not m:
        return [f'{baslik}: başlığın hemen altında **Etiket:** satırı yok ({yaz(dict(proje=["<depo>"], tarih="YYYY-AA-GG", ciddiyet="|".join(CIDDIYET), bulan="<kaynak>", uygulanir=["hepsi"]))})']
    e = coz(m.group(1))
    h = []
    eksik = [a for a in ALANLAR if a not in e]
    if eksik:
        h.append(f'{baslik}: etikette eksik alan: {", ".join(eksik)}')
    fazla = [a for a in e if a not in ALANLAR]
    if fazla:
        h.append(f'{baslik}: etikette bilinmeyen alan: {", ".join(fazla)}')
    for p in e.get('proje', []):
        if p not in gecerli_proje:
            h.append(f'{baslik}: proje "{p}" envanterde yok (araclar/portfoy/envanter.json ya da {"/".join(EK_PROJE)})')
    if 'tarih' in e and not TARIH.match(str(e['tarih'])):
        h.append(f'{baslik}: tarih YYYY-AA-GG olmalı: {e["tarih"]}')
    if 'ciddiyet' in e and e['ciddiyet'] not in CIDDIYET:
        h.append(f'{baslik}: ciddiyet {"/".join(CIDDIYET)} olmalı: {e["ciddiyet"]}')
    if 'bulan' in e and e['bulan'] not in BULAN:
        h.append(f'{baslik}: bulan şunlardan biri olmalı: {", ".join(BULAN)} (gelen: {e["bulan"]})')
    for u in e.get('uygulanir', []):
        if u not in UYGULANIR:
            h.append(f'{baslik}: uygulanir şunlardan biri olmalı: {", ".join(UYGULANIR)} (gelen: {u})')
    return h


def kayitlar(metin):
    """Defterden (bölüm, başlık, alanlar, etiket) listesi."""
    sonuc = []
    bolum = None
    for blok in re.split(r'\n(?=## |### )', metin):
        if blok.startswith('## '):
            bolum = blok.split('\n', 1)[0][3:].strip()
            continue
        if not blok.startswith('### '):
            continue
        baslik = blok.split('\n', 1)[0][4:].strip()
        alanlar = {}
        for ad, deger in re.findall(r'^\*\*([^*:]+):\*\*\s*(.*?)(?=^\*\*[^*:]+:\*\*|\Z)', blok, re.M | re.S):
            alanlar[ad] = deger.strip()
        etiket = coz(alanlar.pop('Etiket')) if 'Etiket' in alanlar else None
        sonuc.append({'bolum': bolum, 'baslik': baslik, 'etiket': etiket, 'alanlar': alanlar})
    return sonuc


def uret(metin):
    """Defterden dizin JSON'u (metin). Sıra defterdeki sıradır; aynı defter her zaman aynı çıktıyı verir."""
    kayit = []
    for i, k in enumerate(kayitlar(metin), 1):
        e = k['etiket'] or {}
        a = k['alanlar']
        kayit.append({
            'sira': i, 'baslik': k['baslik'], 'bolum': k['bolum'],
            'proje': e.get('proje', []), 'tarih': e.get('tarih'), 'ciddiyet': e.get('ciddiyet'),
            'bulan': e.get('bulan'), 'uygulanir': e.get('uygulanir', []),
            'tekrar': '(tekrar)' in k['baslik'],
            'kural': ' '.join(a.get('Kural', '').split()), 'koruma': ' '.join(a.get('Koruma', '').split()),
            'anahtar': [x.strip() for x in a.get('Anahtar', '').split(',') if x.strip()],
        })
    return json.dumps({
        '_aciklama': 'Üretilen dosya: python3 tools/hata-defteri-dizin.py. Kaynak docs/ogrenme/kitapcik/hata-defteri/ ve arşiv hata-defteri.md; '
                     'elle düzenleme. Alanlar ve izinli değerler tools/hata_defteri_etiket.py.',
        'kayitlar': kayit,
    }, ensure_ascii=False, indent=1) + '\n'
