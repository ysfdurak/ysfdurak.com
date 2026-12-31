#!/usr/bin/env python3
"""Hata defterinin kendi kurallarını CI'da denetler: korumasız kayıt girmesin, korumanın gösterdiği dosya silinmesin.

Neden (7 Aralık 2026): 50 kaydın 10'unda Koruma satırı yoktu; biri "(tekrar)" olmasına rağmen. Defterin ilkesi "kuralı insan
hafızasına bırakma" idi ama bu ilkenin kendisi de hafızaya bırakılmıştı.

Denetlenen:
  1. Her kayıtta **Kural:** ve **Koruma:** satırı var.
  2. "(tekrar)" kayıtlarının koruması otomatik: bir test, betik, tarama kuralı ya da iş akışı gösterir.
  3. Korumada adı geçen ve bu depoda olması gereken yol (araclar/, sunucu/, tools/, scripts/, .github/) gerçekten var.
  4. (18 Aralık 2026) Başlığın hemen altında **Etiket:** satırı var; değerleri sabit listelerden (tools/hata_defteri_etiket.py).
  5. (23 Aralık 2026) Yeni kayıt kendi dosyasında (docs/ogrenme/kitapcik/hata-defteri/), biçimi doğru; arşive yeni kayıt girmez.
     Dizin depoda tutulmaz, üretilebildiği denetlenir.
  6. (19 Aralık 2026, --canli) Korumadaki test projenin ana dalında var ve bir CI işinde koşuyor; düzeltmeyi gösteren PR ya
     da dal ana dala girmiş (tools/hata_defteri_canli.py; bugünkü aykırılıklar tools/hata-defteri-taban.json'da).
  7. (20 Aralık 2026'dan sonraki kayıtlar) **Türdeş:** satırı var: aynı hata türündeki hangi projelerde arandı, hangisinde
     bulundu ve hangi PR'la düzeltildi; ya da "yok: <neden>" (yalnız bu projeye özgü). Neden (19 Aralık 2026): "kural
     genelse türdeşlerde aynı gün ara" becerideydi ama denetlenmiyordu; defterde 35 tekrar kaydı birikti, Arıza Defteri'nin
     "sentetik" düzeltmesi Nabız Analiz'de aranmamıştı.
  8. (25 Aralık 2026'dan sonraki kayıtlar) Etiketi uygulanir=hepsi olan kaydın koruması bütün projelere ulaşır: bu
     depodaki ortak bir yolu (araclar/, sablonlar/, sunucu/, tools/, scripts/, .github/; ör. tara.py kuralı, ortak yük
     testi, ortak ekran testi) gösterir ya da "ortak: yok: <neden>" yazar. Neden (24 Aralık 2026): 17-24 Aralık
     kayıtlarının 693'ü "bütün projelere uygulanır" idi, 571'inin koruması tek projede kaldı; Türdeş taraması o günkü
     kodu arıyor, kardeş projede sonra yazılan kod korumasız kalıyordu. Ortak kurallar artık her projenin PR'ında da
     koşar (.github/workflows/portfoy-kurallari.yml, araclar/guvenlik/pr_tara.py).
  9. (31 Aralık 2026'dan sonraki kayıtlar) Türdeş satırı açık iş bırakmaz: "bakılmadı", "aranmadı", "denenecek", "açık iş"
     gibi bir söz varsa kayıt geçmez; türdeş projelerin hepsine bakılır. Neden (30 Aralık 2026): denetim yalnız satırın
     varlığına bakıyordu, 558 kaydın 116'sı böyle bir sözle girmişti; RULA tablosu "taranmadı" yazılıp bırakıldı, altı
     gün sonra aynı hücre indirilen formda yanlış çıktı. Karar kullanıcının: açık iş numarası da geçirmez.
     Satır sayım gibi okunur: etiketteki uygulanir'e göre envanterden beklenen depo listesi çıkar, adı geçmeyen ya da sonucu
     "?" kalan depo eksiktir (kullanıcının önerisi: sistemdeki ile fizikseli karşılaştır). İlgisiz depo da gerekçesiyle anılır.
     Sayım istemeyen: "yok: <neden>" ve satırda `araclar/guvenlik/tara.py` varsa onun taradığı (herkese açık) depolar.
     Her deponun yanında bakılan commit yazar (depo@a1b2c3d, tools/turdes-ara.py): sayımda her rafın kendi barkodu gibi. Aynı
     numara iki depoda geçerse ya da numara o depoda yoksa (--canli) kayıt geçmez; rafa gitmeden yazılan "temiz" böyle yakalanır.
     Aynı tarihten sonra Kural ve Koruma satırı boş da olamaz.
Çalıştırma: python3 tools/hata-defteri-kontrol.py [--canli [--yerel /home/claude] [--hepsi] [--taban]]
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hata_defteri_etiket import ARSIV_SON, DEFTER, coz, defter_metni, denetle_dosyalar, denetle_etiket, projeler, turdes_listesi, uret  # noqa: E402

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OTOMATIK = re.compile(r'test|tara\.py|\.ya?ml|\.sh\b|\.py\b|\.mjs\b|CI\b', re.I)
TURDES_BASLANGIC = '2026-12-20'
ORTAK_BASLANGIC = '2026-12-25'
ORTAK_KORUMA = re.compile(r'`(?:araclar|sablonlar|sunucu|tools|scripts|\.github)/|ortak:\s*yok:', re.I)
TAM_BASLANGIC = '2026-12-31'
# Bakılmamış ya da sonraya bırakılmış türdeş: "bakılmadı", "taranmadığı", "aranacak", "açık iş".
_FIIL = r'(?:aran|taran|bakıl|denen|incelen|sınan|düzeltil|kontrol edil)'
ACIK_TURDES = re.compile(rf'\b(?:{_FIIL}(?:mad[ıi]|med[ıi])\w*|{_FIIL}(?:aca|ece)[kğ]\w*|(?:açık|ayrı|sonraki) iş(?:tir)?)\b', re.I)
TARANAN = re.compile(r'`araclar/guvenlik/tara\.py`')
KANIT = re.compile(r'(?<![\w.-])([\w.-]+)@([0-9a-f]{7,40})\b')
TARIH = re.compile(r'tarih=(\d{4}-\d{2}-\d{2})')
BU_DEPO = re.compile(r'`((?:araclar|sunucu|tools|scripts|\.github)/[^`\s:]+)')


def turdes_eksigi(etiket, turdes):
    """Envanterde olup Türdeş satırında sayılmayan depolar."""
    if re.match(r'yok:\s*\S', turdes, re.I):
        return []
    e = coz(etiket.replace('**Etiket:**', '').strip())
    return [d for d in turdes_listesi(e.get('uygulanir', []), e.get('proje', []), bool(TARANAN.search(turdes)))
            if not re.search(rf'(?<![\w.-]){re.escape(d)}(?![\w-]|\.\w|:\s*\?)', turdes, re.I)]


def turdes_kaniti(etiket, turdes):
    """(commit numarası olmayan depolar, aynı numarayı taşıyan depolar). Numarayı tools/turdes-ara.py yazar."""
    if re.match(r'yok:\s*\S', turdes, re.I):
        return [], []
    e = coz(etiket.replace('**Etiket:**', '').strip())
    no = {d.lower(): n for d, n in KANIT.findall(turdes)}
    beklenen = turdes_listesi(e.get('uygulanir', []), e.get('proje', []), bool(TARANAN.search(turdes)))
    sayi = collections.Counter(n[:7] for n in no.values())
    return [d for d in beklenen if d.lower() not in no], [d for d in no if sayi[no[d][:7]] > 1]


def denetle(metin, gecerli_proje=None):
    hatalar = []
    gecerli_proje = set(gecerli_proje if gecerli_proje is not None else projeler())
    if re.search(r'^(<<<<<<<|>>>>>>>) ', metin, re.M):   # 22 Aralık 2026: çakışma işareti dala kadar gitti, denetim yeşildi
        hatalar.append('birleştirme çakışması işareti kalmış (<<<<<<< ya da >>>>>>>)')
    gorulen = set()
    for parca in re.split(r'\n### ', metin)[1:]:
        baslik = parca.split('\n', 1)[0].strip()
        if baslik in gorulen:   # 28 Aralık 2026: aynı olay iki dosyada kaldı, soru kimlikleri çakıştı
            hatalar.append(f'{baslik}: aynı başlık iki kayıtta; biri silinir ya da birleştirilir')
        gorulen.add(baslik)
        hatalar.extend(denetle_etiket(baslik, parca, gecerli_proje))
        koruma = re.search(r'^\*\*Koruma:\*\*(.*)$', parca, re.M)
        tarih = TARIH.search(parca.split('\n', 2)[1] if '\n' in parca else '')
        turdes = re.search(r'^\*\*Türdeş:\*\*\s*(\S.*)$', parca, re.M)
        if tarih and tarih.group(1) >= TURDES_BASLANGIC and not turdes:
            hatalar.append(f'{baslik}: **Türdeş:** satırı yok (aynı türdeki projelerde arandı mı, nerede bulundu, hangi PR; ya da "yok: <neden>")')
        yeni = bool(tarih and tarih.group(1) >= TAM_BASLANGIC)
        acik = yeni and turdes and ACIK_TURDES.search(turdes.group(1))
        if acik:
            hatalar.append(f'{baslik}: Türdeş satırı işi açık bırakıyor ("{acik.group(0)}"): türdeş projelerin hepsine bak, '
                           'komutu ve sonucu yaz; kayıt ondan sonra girer')
        eksik = turdes_eksigi(parca.split('\n', 2)[1], turdes.group(1)) if yeni and turdes else []
        if eksik:
            hatalar.append(f'{baslik}: Türdeş sayımı eksik, bakılmayan depo ({len(eksik)}): {", ".join(eksik)}. '
                           'Her birini sonucuyla yaz; ilgisizse nedeniyle say')
        elif yeni and turdes:
            kanitsiz, ayni = turdes_kaniti(parca.split('\n', 2)[1], turdes.group(1))
            if kanitsiz:
                hatalar.append(f'{baslik}: bakıldığının kanıtı yok ({len(kanitsiz)}): {", ".join(kanitsiz)}. python3 tools/turdes-ara.py '
                               'her depoyu arar ve commit numarasıyla yazar (depo@a1b2c3d)')
            if ayni:
                hatalar.append(f'{baslik}: aynı commit numarası birden çok depoda: {", ".join(ayni)}. Her deponun numarası kendine aittir')
        for ad in ('Kural', 'Koruma') if yeni else ():
            if re.search(rf'^\*\*{ad}:\*\*[ \t]*$', parca, re.M):
                hatalar.append(f'{baslik}: **{ad}:** satırı boş')
        if not re.search(r'^\*\*Kural:\*\*', parca, re.M):
            hatalar.append(f'{baslik}: **Kural:** satırı yok')
        if not koruma:
            hatalar.append(f'{baslik}: **Koruma:** satırı yok (otomatikleşmiyorsa nedenini Koruma satırına yaz)')
            continue
        etiket = parca.split('\n', 2)[1] if '\n' in parca else ''
        if tarih and tarih.group(1) >= ORTAK_BASLANGIC and re.search(r'uygulanir=[^·]*\bhepsi\b', etiket) \
                and not ORTAK_KORUMA.search(koruma.group(1)):
            hatalar.append(f'{baslik}: uygulanir=hepsi ama koruma tek projede: ortak bir kural göster (ör. araclar/guvenlik/tara.py, '
                           'her projenin PR\'ında koşar) ya da Koruma satırına "ortak: yok: <neden>" yaz')
        if '(tekrar)' in baslik and not OTOMATIK.search(koruma.group(1)):
            hatalar.append(f'{baslik}: tekrar eden hatanın koruması otomatik değil (test, betik, tarama ya da iş akışı göster)')
        for yol in BU_DEPO.findall(koruma.group(1)):
            if not os.path.exists(os.path.join(KOK, yol.split('::')[0].rstrip('.,)'))):
                hatalar.append(f'{baslik}: korumadaki yol bu depoda yok: {yol}')
    return hatalar


def arsive_yeni(arsiv):
    return [f'{p.splitlines()[0]}: arşive yeni kayıt yazılmaz; python3 tools/hata-defteri-yeni.py ile ayrı dosya aç'
            for p in re.split(r'\n### ', arsiv)[1:] if (t := TARIH.search(p)) and t.group(1) > ARSIV_SON]


if __name__ == '__main__':
    metin = defter_metni()
    h = denetle(metin) + denetle_dosyalar()
    with open(DEFTER, encoding='utf-8') as f:
        h += arsive_yeni(f.read())
    uret(metin)
    for x in h:
        print('HATA  ' + x)
    print(f'Hata defteri: {len(h)} sorun' if h else 'Hata defteri: her kaydın kuralı ve koruması var')
    if '--canli' in sys.argv:
        from hata_defteri_canli import calistir  # noqa: E402
        yerel = sys.argv[sys.argv.index('--yerel') + 1] if '--yerel' in sys.argv else None
        yeni, bakilamadi, bakilan, tabanda, eski = calistir(metin, yerel, '--taban' in sys.argv)
        for x in yeni:
            print('HATA  ' + x)
        if '--hepsi' in sys.argv:
            for x in eski:
                print('TABAN ' + x)
        print(f'Depolar arası: {bakilan} koruma/düzeltme bakıldı; {len(yeni)} yeni aykırılık; tabanda bekleyen {tabanda}'
              + (f'; bakılamayan depo: {", ".join(bakilamadi)}' if bakilamadi else ''))
        h += yeni
    sys.exit(1 if h else 0)
