#!/usr/bin/env python3
"""Etiketi olmayan hata defteri kayıtlarına **Etiket:** satırı ekler (18 Aralık 2026'da geçmiş 434 kayıt için yazıldı).

Kurallar metne dayanır, tahmin yapmaz: metinden çıkmayan değer "belirsiz" olur.
  proje     "Nerede" satırında geçen proje adları (eş anlamlılar aşağıda); yoksa ortak altyapı ya da Claude'un ortamı.
  tarih     "Nerede"de, yoksa kaydın içinde yazan ilk tarih; yoksa kaydın deftere eklendiği commit'in tarihi (defterin
            açıldığı toplu commit hariç: oradaki tarih hatanın değil yazımın tarihidir, "belirsiz" kalır).
  ciddiyet  "Ne oldu" + "Kök neden" metnindeki açık işaretler (veri kaybı, başkası adına işlem, yanlış hesap → kritik ...);
            işaret yoksa belirsiz. Ön kontrolde proje proje bakılırken düzeltilir.
  bulan     "Nasıl yakalandı" metninin sabit listeye eşlenmesi; eşlenemezse belirsiz.
  uygulanir kayıttaki teknoloji işaretleri (docker, wrangler, PySide, MCP ...); işaret yoksa hepsi (her projede bakılır).
Çalıştırma: python3 tools/hata-defteri-etiketle.py [--kuru] [--elle dosya.json]
  --kuru  yazmadan dağılımı gösterir
  --elle  {"ciddiyet": {"<sıra>": "kritik", ...}, "bulan": {"<sıra>": "claude", ...}}: kayıtları okuyarak verilmiş
          değerler (sıra = defterdeki 1'den başlayan kayıt sırası); işaret eşlemesinin önüne geçer. 18 Aralık 2026'da
          434 kaydın ciddiyeti başlık ve "Ne oldu" okunarak tek tek verildi; işaret eşlemesi %72 belirsiz bırakıyordu.
"""
import collections
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hata_defteri_etiket import DEFTER, KOK, SATIR, projeler, yaz  # noqa: E402

ILK_COMMIT = '43b5f7d'  # defteri açan toplu commit (#166, 5 Aralık 2026)
AYLAR = {'Ocak': 1, 'Şubat': 2, 'Mart': 3, 'Nisan': 4, 'Mayıs': 5, 'Haziran': 6, 'Temmuz': 7, 'Ağustos': 8,
         'Eylül': 9, 'Ekim': 10, 'Kasım': 11, 'Aralık': 12}
TARIH_METIN = re.compile(r'(\d{1,2}) (' + '|'.join(AYLAR) + r') (20\d\d)')

# Defterde geçen adlar → envanterdeki depo adı. Uzun adlar önce aranır.
ESLER = {
    'pusula-is-takip': ['Pusula'], 'emanet': ['Emanet', 'Usta'], 'ivme-oneri-kaizen': ['İvme'],
    'destek-merkezi': ['Destek Merkezi', 'Destek'], 'ariza-defteri': ['Arıza Defteri'], 'nabiz-analiz': ['Nabız Analiz'],
    'nabiz': ['Nabız'], 'kalkan': ['Kalkan'], 'zimmet': ['Zimmet'], 'termin-olasiligi': ['Termin Olasılığı', 'Termin'],
    'diyalog-atolyesi': ['Diyalog Atölyesi', 'Diyalog'], 'aday_atolyesi': ['Aday Atölyesi', 'Aday'],
    'sirdas': ['Sırdaş'], 'video-zaman-etudu': ['Video İş Etüdü', 'Video Zaman Etüdü', 'Zaman Etüdü', 'Video Zaman'],
    'ShiftFlow': ['ShiftFlow'], 'sentetik-veri-atolyesi': ['Sentetik Veri Atölyesi', 'Sentetik Veri'],
    'butce-sapmasi-rapor-otomasyonu': ['Bütçe Sapması', 'Bütçe'], 'durus-ergonomi': ['Duruş'],
    'measure-sieve': ['Measure Sieve', 'Ölçü Eleği'], 'kiyas': ['Kıyas'], 'sorgu-haritasi': ['Sorgu Haritası'],
    'ingilizce-ogrenme-atolyesi': ['İngilizce Atölyesi'], 'warehouse-decision-lab': ['Warehouse Decision Lab', 'WDL'],
    'kivilcim-zihin-oyunlari': ['Kıvılcım'], 'unite-atolyesi': ['Ünite Atölyesi'], 'kesit-powerbi': ['Kesit Power BI'],
    'kesit-sql': ['Kesit SQL'], 'kesit-python': ['Kesit Python'], 'kesit-excel': ['Kesit Excel'],
    'kesit-istatistik': ['Kesit İstatistik'], 'tesvik-laboratuvari': ['Teşvik Laboratuvarı', 'Teşvik'],
    'ysfdurak.github.io': ['ysfdurak.github.io'], 'ysfdurak.com': ['ysfdurak.com'],
}

CIDDIYET_ISARET = [
    ('kritik', r'veri kayb|kaybol|silindi|siliniyor|sil(di|iyordu)\b.*(veri|kayıt)|sızıntı|sızdı|sızıyordu|yetkisiz|'
               r'başkası(nın)? adına|başkasının (kaydı|verisi|listesi)|kimlik doğrula|parola|şifre(si)? (görün|açık)|'
               r'xss|enjeksiyon|csrf|yanlış (hesap|sonuç|puan|skor|toplam|oran|değer|sayı)|hatalı (hesap|sonuç|skor)|'
               r'ters (hesap|işaret)|bozuk veri|veri bozul'),
    ('yuksek', r'yapılamıyor|yapılamadı|açılmıyor|açılmadı|çalışmıyor|çalışmadı|çöktü|çöküyor|\b500\b|kilitlen|'
               r'izin veriyordu|engellemiyordu|alabiliyordu|girilebiliyordu|kaydedilemiyor|kaydedilmiyordu|'
               r'hiç (çalışmadı|açılmadı|görünmedi|gelmedi)|kurulam|indirilemi|yüklenmi(yor|di)|donuyor|dondu'),
    ('orta', r'yavaş|kafa karıştır|anlaşılmıyor|anlaşılmadı|yanıltıcı|tutarsız|gecikm|karıştırılıyor|beklenmedik|eksik'),
    ('dusuk', r'taşma|taşıyor|hizala|renk|kontrast|yazım|imla|ikon|boşluk|kayma|odak halkası'),
]

BULAN_ISARET = [
    ('kor-test-saha', r'kör test'),
    ('hoyrat-test', r'hoyrat'),
    ('kullanici', r'kullanıcı(nın|ya) (saha|paylaştığı|"|“)|kullanıcının (saha bilgisi|paylaştığı)|ürün sahibi|kullanıcıya .* soruldu|kullanıcı kararıyla|kullanıcı(nın)? (bildir|fark|söyle|sor|ekran görüntüsü|denemesi)|kullanıcı .*fark etti'),
    ('ajan', r'ajan'),
    ('cok-gozlu-tarama', r'çok gözlü|iki ajanlı|kullanıcı gözüyle|ikinci denetim|üçüncü denetim|yeniden denetim|iki incelemeci|bağımsız doğrulayıcı|denetçi|hiç bilmeyen biri gibi'),
    ('yontem-denetimi', r'yöntem uygunluğu'),
    ('yuk-testi', r'yük testi|k6\b|1000 kişi'),
    ('guvenlik-taramasi', r'güvenlik taraması|tara\.py|codeql|dependabot'),
    ('canli-izleme', r'canlıda|canlı (sitede|ortamda|panelde)|nöbetçi|izleme|gece (testi|koşusu|raporu)|sağlık kontrolü|search console|sabah sistem kontrolü'),
    ('ci-test', r'\bci\b|iş akışı|actions|duman testi|ekran testi|görsel fark|test(ler)?i? (kırmızı|düştü|yakaladı)'),
    ('claude', r'claude|kendi (denemesi|kontrolü)|yerel(de)? (deneme|test)|alan uzmanı|incelemesi|incelemede|denetim(i|inde)|denetim modeli|elle|karşılaştır|okunarak|okurken|gerçek bilgisayar|gerçek excel|windows.ta gerçek|yazılırken|yenilenirken|güncellenirken|ölçüm seti|hız betiği|sağduyu|görüntü|yazdırılınca|kod okuma|kodu okundu|ilk kez|denerken|çalıştırılı|döküldü|sayılıp|toplanıp|toplandı|aranınca'),
]

UYGULANIR_ISARET = [
    ('vps', r'docker|compose|caddy|postgres|\bvps\b|systemd|cron|konteyner|kap(ta|ın|lar)\b|ters vekil|ufw|ssh'),
    ('worker', r'wrangler|workers?\b|\bd1\b|cloudflare pages|workerd'),
    ('masaustu', r'pyside|qt\b|windows|\.cmd|\.bat|powershell|excel makro|vba|masaüstü|\.exe|inno setup|access istemci'),
    ('mcp', r'\bmcp\b'),
]


def proje_bul(nerede, bolum):
    bulunan, kalan = [], nerede
    adlar = sorted(((ad, depo) for depo, l in ESLER.items() for ad in l), key=lambda x: -len(x[0]))
    for ad, depo in adlar:
        if re.search(r'(?<![\wçğıöşü])' + re.escape(ad) + r'(?![\wçğıöşü])', kalan):
            if depo not in bulunan:
                bulunan.append(depo)
            kalan = kalan.replace(ad, ' ')
    if bulunan:
        return bulunan
    if bolum.startswith("Claude'un") or "Claude'un" in nerede:
        return ['claude-ortami']
    return ['ortak']


def tarih_bul(metin):
    m = TARIH_METIN.search(metin)
    return f'{m.group(3)}-{AYLAR[m.group(2)]:02d}-{int(m.group(1)):02d}' if m else None


def blame_tarihleri(metin):
    """Başlık satırı → (commit, tarih), git blame ile."""
    cikti = subprocess.run(['git', 'blame', '--line-porcelain', '--', os.path.relpath(DEFTER, KOK)], cwd=KOK,
                           capture_output=True, text=True, check=True).stdout
    sonuc, commit, zaman = {}, None, None
    for satir in cikti.splitlines():
        if re.match(r'^[0-9a-f]{40} ', satir):
            commit = satir[:40]
        elif satir.startswith('author-time '):
            zaman = int(satir.split()[1])
        elif satir.startswith('\t### '):
            import datetime
            gun = datetime.datetime.fromtimestamp(zaman, datetime.timezone(datetime.timedelta(hours=3))).date().isoformat()
            sonuc[satir[5:].strip()] = (commit, gun)
    return sonuc


def kucuk(metin):
    # Python'da 'İ'.lower() noktalı 'i̇' verir; "İkinci denetim" eşleşmiyordu (18 Aralık 2026).
    return metin.replace('İ', 'i').lower()


def esle(metin, isaretler, varsayilan, coklu=False):
    k = kucuk(metin)
    bulunan = [ad for ad, desen in isaretler if re.search(desen, k)]
    if coklu:
        return bulunan or [varsayilan]
    return bulunan[0] if bulunan else varsayilan


def etiketle(metin, blame, elle=None):
    elle = elle or {}
    satirlar = metin.split('\n')
    cikti, bolum, sayac = [], '', collections.Counter()
    i = sira = 0
    while i < len(satirlar):
        s = satirlar[i]
        cikti.append(s)
        if s.startswith('## '):
            bolum = s[3:].strip()
        if s.startswith('### '):
            sira += 1
            j = i + 1
            while j < len(satirlar) and not satirlar[j].strip():
                j += 1
            if j < len(satirlar) and SATIR.match(satirlar[j]):
                i += 1
                continue
            son = j
            while son < len(satirlar) and not satirlar[son].startswith(('### ', '## ')):
                son += 1
            govde = '\n'.join(satirlar[i + 1:son])
            alan = lambda ad: (re.search(r'^\*\*' + ad + r':\*\*\s*(.*)$', govde, re.M) or [None, ''])[1]  # noqa: E731
            baslik = s[4:].strip()
            tarih = tarih_bul(alan('Nerede')) or tarih_bul(govde)
            if not tarih:
                c, gun = blame.get(baslik, (None, None))
                tarih = gun if c and not c.startswith(ILK_COMMIT) else 'belirsiz'
            etiket = {
                'proje': proje_bul(alan('Nerede'), bolum),
                'tarih': tarih,
                'ciddiyet': esle(alan('Ne oldu') + ' ' + alan('Kök neden') + ' ' + baslik, CIDDIYET_ISARET, 'belirsiz'),
                'bulan': esle(alan('Nasıl yakalandı'), BULAN_ISARET, 'belirsiz'),
                'uygulanir': ['claude-ortami'] if bolum.startswith("Claude'un") else esle(govde, UYGULANIR_ISARET, 'hepsi', True),
            }
            if str(sira) in elle.get('ciddiyet', {}):
                etiket['ciddiyet'] = elle['ciddiyet'][str(sira)]
            if etiket['bulan'] == 'belirsiz' and str(sira) in elle.get('bulan', {}):
                etiket['bulan'] = elle['bulan'][str(sira)]
            for a in ('ciddiyet', 'bulan'):
                sayac[f'{a}={etiket[a]}'] += 1
            sayac['tarih=belirsiz' if etiket['tarih'] == 'belirsiz' else 'tarih=var'] += 1
            for p in etiket['proje']:
                sayac[f'proje={p}'] += 1
            for u in etiket['uygulanir']:
                sayac[f'uygulanir={u}'] += 1
            cikti.append(yaz(etiket))
        i += 1
    return '\n'.join(cikti), sayac


if __name__ == '__main__':
    with open(DEFTER, encoding='utf-8') as f:
        metin = f.read()
    elle = {}
    if '--elle' in sys.argv:
        import json
        with open(sys.argv[sys.argv.index('--elle') + 1], encoding='utf-8') as f:
            elle = json.load(f)
    yeni, sayac = etiketle(metin, blame_tarihleri(metin), elle)
    gecerli = set(projeler())
    eksik = [k for k in sayac if k.startswith('proje=') and k[6:] not in gecerli]
    if eksik:
        raise SystemExit(f'Envanterde olmayan proje: {eksik}')
    for k, v in sorted(sayac.items()):
        print(f'{v:4d}  {k}')
    if '--kuru' not in sys.argv:
        with open(DEFTER, 'w', encoding='utf-8') as f:
            f.write(yeni)
        print('Defter yazıldı.')
