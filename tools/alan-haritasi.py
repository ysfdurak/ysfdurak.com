#!/usr/bin/env python3
"""Alan haritası: proje × alan, o alana en son ne zaman bakıldı (19 Aralık 2026 kararı).

Neden: Bir alana ilk kez bakınca hata toplu çıkıyor (MCP turu 19 Aralık: 18 projenin hepsinde bulgu; önceki gün yetki,
ondan önce ekran testleri). Bugünkü bulgu sayısı "en sorunlu alan" demek değil, "en az bakılan alan" demek. Sıradaki
alanı boş hücreler belirler.

Kaynaklar (otomatik, tahmin değil):
  - hata defteri (docs/ogrenme/kitapcik/hata-defteri/ ve arşiv): projeyi içeren ve alanın anahtar sözcüklerine uyan en yeni kayıt
  - ön test kayıtları: on-test/mcp/<proje>.md (MCP), on-test/isleyis/<proje>.md (işleyiş turu)
  - gece yük testi: sablonlar/kurum-paketi/yuk/ortak/projeler.json (sürekli bakılıyor sayılır)
Sınır: defterde kayıt olmaması "bakılmadı" demek değil, "bakıldığına dair iz yok" demektir; tablo bunu ayırmaz.
Uygulanmayan alan (ör. sunucusuz projede yedek) "–" yazılır.

Kullanım: python3 tools/alan-haritasi.py            # docs/ALAN_HARITASI.md'yi yeniden yazar
          python3 tools/alan-haritasi.py --bos      # yalnız boş hücreleri listeler
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hata_defteri_etiket import defter_metni, uret  # noqa: E402

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CIKTI = os.path.join(KOK, 'docs', 'ALAN_HARITASI.md')
# Sahada elde kullanılan projeler (ön test 4b, saha cihazı profili)
SAHA = {'zimmet', 'nabiz', 'kalkan', 'ariza-defteri', 'emanet', 'pusula-is-takip', 'destek-merkezi'}

# alan → (anahtar sözcük deseni, hangi proje türlerine uygulanır; None = hepsi)
ALANLAR = {
    'Yetki ve rol': (r'yetki|rol\b|kapsam|kim g[öo]r|IDOR|amir|y[öo]netici', {'vps', 'worker'}),
    'İşleyiş (kim ne yapar)': (None, {'vps', 'worker'}),
    'MCP': (r'\bMCP\b', None),
    'İçe aktarma': (r'i[çc]e aktar|CSV|xlsx|import', None),
    'Sayının tanımı': (r'oran|uyum|OEE|ortalama|toplam|say[ıi]m|y[üu]zde|KPI|hesap', None),
    'Tarih ve saat': (r'UTC|saat dilimi|bug[üu]n|vardiya g[üu]n|ay sonu|tarih', None),
    'Yük': (r'y[üu]k testi|1000 ki[şs]i|k6|bellek|OOM|yava[şs]', {'vps', 'worker'}),
    'Yedek ve geri dönüş': (r'yedek|geri y[üu]kle|restore', {'vps'}),
    'Sürüm geçişi': (r's[üu]r[üu]m ge[çc]i[şs]i|eski s[üu]r[üu]m|migration|veri ta[şs][ıi]ma', {'vps', 'worker', 'masaustu'}),
    'Kurum kurulumu': (r'kurum kurulum|kurum kipi|kurulum kiti|KURUMA_HAZIR', 'kurum'),
    'Erişilebilirlik': (r'eri[şs]ilebilir|ekran okuyucu|aria|kontrast|klavye', None),
    'Saha cihazı': (r'saha cihaz|eldiven|ortak cihaz|el terminali|zay[ıi]f a[ğg]', 'saha'),
    'Benimseme ve ölçüm': (r'kullan[ıi]m [öo]l[çc]|benimse|pilot|geri bildirim d[üu][ğg]', None),
    # 19 Aralık 2026: bakış açıları turu (operasyon, yalın, İK, yazılımcı, analist, scrum master, UI/UX)
    'Kesinti süreci (operasyon)': (r'kesinti|sistem [çc][öo]k|[çc]evrimd[ıi][şs][ıi]|ka[ğg][ıi]t|offline|ba[ğg]lant[ıi]s[ıi]z', 'saha'),
    'Kayıt süresi ve dokunuş (yalın)': (r'dokunu[şs]|t[ıi]klama say|ad[ıi]m say|kay[ıi]t s[üu]resi|[çc]ift giri[şs]|israf', None),
    'Devreye alma ve ayrılış (İK)': (r'e[ğg]itim|ilk g[üu]n|ayr[ıi]l[ıi][şs]|hesab[ıi] kapat|devret|PIN kilid', {'vps', 'worker'}),
    'Canlı hata izleme (yazılımcı)': (r'canl[ıi]da hata|izleme|alarm|sa[ğg]l[ıi]k kontrol|kesinti izle|is-izleme', {'vps', 'worker'}),
    'Tanım değişince eski rapor (analist)': (r'tan[ıi]m de[ğg]i[şs]|eski rapor|geriye d[öo]n[üu]k|form[üu]l de[ğg]i[şs]', None),
    'Bitti tanımı (scrum)': (r'bitti tan[ıi]m|kabul kriter|hazır i[şs]areti', None),
    'İlk kullanım (UI/UX)': (r'ilk kullan[ıi]m|kar[şs][ıi]lama|onboarding|bo[şs] durum|ilk a[çc][ıi]l[ıi][şs]|yeni kullan[ıi]c[ıi] tur', None),
}


def oku(yol, varsayilan=None):
    try:
        with open(os.path.join(KOK, yol), encoding='utf-8') as f:
            return json.load(f) if yol.endswith('.json') else f.read()
    except FileNotFoundError:
        return varsayilan


def harita():
    env = oku('araclar/portfoy/envanter.json')['depolar']
    defter = json.loads(uret(defter_metni()))
    kayitlar = defter['kayitlar'] if isinstance(defter, dict) else defter
    yuk = oku('sablonlar/kurum-paketi/yuk/ortak/projeler.json', {'projeler': {}})['projeler']
    yukte = {v['depo'].split('/')[1] for v in yuk.values()}
    satirlar = {}
    for p, e in sorted(env.items()):
        # Ürün olmayan depolar (portföy sitesi, profil, arşiv): kurum kurulumu gerekmeyen ve statik/belge/gizli olanlar
        if p == 'ysfdurak.com' or (e.get('kurum', {}).get('durum') == 'gerekmez' and set(e.get('tur', [])) <= {'statik', 'belge', 'gizli'}):
            continue
        tur = set(e.get('tur', []))
        mcp_var = 'MCP' in e.get('surumler', [])
        h = {}
        for alan, (desen, turler) in ALANLAR.items():
            uygun = (p in SAHA) if turler == 'saha' else (e.get('kurum', {}).get('durum') != 'gerekmez') if turler == 'kurum' else (not turler or bool(tur & turler))
            if not uygun or (alan == 'MCP' and not mcp_var):
                h[alan] = '–'
                continue
            tarih = ''
            if desen:
                rx = re.compile(desen, re.I)
                uyan = [k for k in kayitlar if p in (k.get('proje') or []) and rx.search(' '.join(str(k.get(a, '')) for a in ('baslik', 'anahtar', 'kural')))]
                tarih = max((k.get('tarih') or '' for k in uyan), default='')
                tarih = tarih if re.match(r'\d{4}-', tarih) else ('eski' if uyan else '')
            if alan == 'MCP' and os.path.exists(os.path.join(KOK, 'on-test', 'mcp', f'{p}.md')):
                tarih = max(tarih, '2026-12-19')
            if alan == 'İşleyiş (kim ne yapar)' and os.path.exists(os.path.join(KOK, 'on-test', 'isleyis', f'{p}.md')):
                tarih = 'yapıldı'
            if alan == 'Kurum kurulumu' and not tarih and e.get('kurum', {}).get('durum') == 'hazir':
                tarih = 'kit hazır'   # kit var; kurumda gerçekten kurulmadı
            if alan == 'Yük' and p in yukte:
                tarih = 'her gece'
            h[alan] = tarih
        satirlar[p] = h
    return satirlar


def yaz(satirlar):
    alanlar = list(ALANLAR)
    bos = sum(1 for h in satirlar.values() for v in h.values() if v == '')
    out = ['# Alan haritası', '',
           'Proje × alan: o alana dair en yeni iz (hata defteri kaydı, ön test kaydı ya da sürekli test). **Boş hücre:** hiç iz yok, '
           'sıradaki inceleme buradan seçilir. **–**: alan bu projeye uygulanmaz. Kayıt olmaması "bakılmadı" demek değil, '
           '"bakıldığına dair iz yok" demektir. Üretici: `python3 tools/alan-haritasi.py` (elle düzenlenmez).', '',
           f'Boş hücre: **{bos}**', '',
           '| Proje | ' + ' | '.join(alanlar) + ' |', '|---|' + '---|' * len(alanlar)]
    for p, h in satirlar.items():
        out.append(f'| {p} | ' + ' | '.join(h[a] or ' ' for a in alanlar) + ' |')
    out += ['', '## Alan başına boş hücre', '', '| Alan | Boş | Projeler |', '|---|---|---|']
    for a in alanlar:
        b = [p for p, h in satirlar.items() if h[a] == '']
        out.append(f'| {a} | {len(b)} | {", ".join(b)} |')
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    s = harita()
    if '--bos' in sys.argv:
        for a in ALANLAR:
            b = [p for p, h in s.items() if h[a] == '']
            print(f'{a}: {len(b)} boş — {", ".join(b)}')
    else:
        with open(CIKTI, 'w', encoding='utf-8') as f:
            f.write(yaz(s))
        print(f'{CIKTI} yazıldı')
