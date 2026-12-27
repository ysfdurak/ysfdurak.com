"""Görsel fark testi: canlı sitelerin ilk ekranını telefonda (390 px) ve masaüstünde (1280 px) çeker, bir önceki çekimle
karşılaştırır ve iki hatayı görüntüye bakmadan yakalar: yatay taşma ve konsol hatası.

Neden (Aralık 2026): hata defterindeki arayüz hatalarının çoğu (taşan kod kartı, yazının üstüne binen numara dairesi,
açılışta kayan alt bilgi) teknik testlerden geçmiş, gözle bulunmuştu. Bu iş gözün yaptığını her gün tekrarlar.

Kullanım: python3 gorsel.py siteler.json izler.json onceki/ sonuc/
  siteler.json : araclar/istemci/siteler.json (aynı liste; yeni canlı proje oraya eklenir)
  izler.json   : sitenin bugünkü yayın izi (araclar/istemci/sec.py yazar); izi aynı olup görünümü değişen site şüphelidir
  onceki/      : bir önceki çekimler ve durum.json (iş akışında önbellekten gelir; yoksa ilk çekim)
  sonuc/       : yeni çekimler (bir sonraki koşunun "önceki"si), fark görüntüleri, ozet.md, ozet.json
  maske.json   : (bu klasörde) site başına gizlenecek CSS seçicileri: tarih, rastgele örnek gibi her gün değişen alanlar
  beklenen.json: (bu klasörde) site başına beklenen konsol iletileri (ör. misafirin oturum sorgusuna 401); sayfa hatası hariç
Bulgu (çıkış kodu 1):
  - 390 px'te yatay taşma (sayfa ekrandan geniş) ya da konsol/sayfa hatası ya da 400+ yanıt;
  - yayın izi değişmediği hâlde ilk ekran %FARK_ESIK'ten fazla değişti ve bu üst üste iki koşuda sürdü.
  - masaüstünde çalışan sayfanın (sunucunun döndürdüğü ve betiklerin kurduğu DOM) açıklama ya da paylaşım başlığı etiketi
    yok (hata defteri: "Statik HTML taraması sunucunun eklediği etiketleri görmedi": "yok" kararı depodaki dosyadan değil
    çalışan sayfadan verilir; etiket.json'daki site/etiket istisnadır);
  - masaüstünde erişilebilir adı boş düğme ya da bağlantı. Ad Chromium'un erişilebilirlik ağacından (iç öğelerden hesaplanan
    ad dahil) okunur; Claude'un tarayıcı aracı iç öğe adını göstermediği için oradaki "adsız" yanlış alarm verebilir
    (hata defteri: "Tarayıcı aracının erişilebilirlik ağacı içerikten gelen adı göstermedi").
Yeni yayından sonraki değişim bulgu değildir: fark görüntüsü "gözden geçir" diye özete girer.
"""
import json
import os
import pathlib
import sys

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

GENISLIK = {'telefon': (390, 844), 'masaustu': (1280, 800)}
FARK_ESIK = 1.0  # yüzde
UA = 'ysfdurak-gorsel-fark/1 (+https://ysfdurak.com) HeadlessChrome'
SAKIN = '*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}'
ETIKET_JS = """() => {
  const m = s => (document.querySelector(s)?.getAttribute('content') || '').trim();
  return { aciklama: !!m('meta[name="description"]'), paylasim: !!(m('meta[property="og:title"]') || m('meta[name="og:title"]')) };
}"""


def adsizlar(sayfa, sinir=5):
    """Chromium'un hesapladığı erişilebilir adı boş olan düğme ve bağlantılar (gizli olanlar hariç)."""
    cdp = sayfa.context.new_cdp_session(sayfa)
    try:
        dugumler = cdp.send('Accessibility.getFullAXTree')['nodes']
        sonuc = []
        for n in dugumler:
            rol = (n.get('role') or {}).get('value')
            if n.get('ignored') or rol not in ('button', 'link') or ((n.get('name') or {}).get('value') or '').strip():
                continue
            try:
                html = cdp.send('DOM.getOuterHTML', {'backendNodeId': n['backendDOMNodeId']})['outerHTML']
            except Exception:
                html = '?'
            sonuc.append(f'{rol}: {" ".join(html.split())[:90]}')
            if len(sonuc) >= sinir:
                break
        return sonuc
    finally:
        cdp.detach()


TASMA_JS = """() => {
  const g = document.documentElement.clientWidth, sw = document.documentElement.scrollWidth;
  if (sw <= g + 1) return null;
  // Taşanlar: ekranın sağından çıkan ya da içeriği kutusundan taşan (overflow görünür) öğeler; en içtekiler asıl nedendir.
  // Ekranın içinde kalan ve taşmayı kesen (overflow ≠ visible) bir atanın içindeki öğe sayfayı genişletmez: kartın içindeki
  // süs SVG'si (Kıvılcım, 19 Aralık 2026: "taşan: span, circle, circle") asıl nedenin yerini almasın diye ayıklanır.
  const kesik = e => { for (let p = e.parentElement; p && p !== document.body; p = p.parentElement) {
    if (getComputedStyle(p).overflowX !== 'visible' && p.getBoundingClientRect().right <= g + 1) return true; } return false; };
  const tasan = [...document.querySelectorAll('body *')].filter(e => {
    const st = getComputedStyle(e), r = e.getBoundingClientRect();
    if (!r.width || st.position === 'fixed') return false;
    return (r.right > g + 1 && !kesik(e)) || (e.scrollWidth > e.clientWidth + 1 && st.overflowX === 'visible');
  }).filter((e, _, a) => !a.some(c => c !== e && e.contains(c))).slice(0, 3)
    .map(e => { const ad = x => x.tagName.toLowerCase() + (x.id ? '#' + x.id : '') + (x.classList[0] ? '.' + x.classList[0] : '');
      // Sabah kontrolü sayfayı açamadan düzeltebilsin: öğenin sağ kenarı, iki atası ve metninin başı (19 Aralık 2026)
      const ata = [e.parentElement, e.parentElement && e.parentElement.parentElement].filter(Boolean).map(ad).join(' < ');
      const metin = (e.textContent || '').trim().replace(/\\s+/g, ' ').slice(0, 24);
      return ad(e) + ' (sağ ' + Math.round(e.getBoundingClientRect().right) + ' px' + (ata ? ', ' + ata : '') + (metin ? ', «' + metin + '»' : '') + ')'; });
  return { genislik: sw, ekran: g, tasan };
}"""


# Değişen alanın hangi öğe olduğu (27 Aralık 2026): Kıvılcım masaüstünde iki gece "yayın değişmeden %2.25" bulgusu çıktı, fark
# görüntüsü iş çıktısındaydı ve oturumdan indirilemedi; maskeye hangi seçicinin gireceği tahminle aranıyordu. Her çekimde
# görünen öğelerin kutusu yazılır, değişen piksellerin kutusuyla kesişen en küçük öğeler bulgu satırına seçici olarak girer.
OGELER_JS = """() => {
  const ad = x => x.tagName.toLowerCase() + (x.id ? '#' + x.id : '') + (x.classList[0] ? '.' + x.classList[0] : '');
  const yol = e => { const p = e.parentElement; return p && p !== document.body ? ad(p) + ' > ' + ad(e) : ad(e); };
  const W = innerWidth, H = innerHeight, sonuc = [];
  for (const e of document.querySelectorAll('body *')) {
    const st = getComputedStyle(e);
    if (st.visibility === 'hidden' || st.display === 'none' || +st.opacity === 0) continue;
    const r = e.getBoundingClientRect();
    if (r.width < 2 || r.height < 2 || r.bottom <= 0 || r.right <= 0 || r.top >= H || r.left >= W) continue;
    const metin = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(' ').trim().replace(/\\s+/g, ' ');
    sonuc.push({ s: yol(e), r: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)], t: metin.slice(0, 30) });
    if (sonuc.length >= 1500) break;
  }
  return sonuc;
}"""


def degisen_ogeler(kutu, *listeler, en_cok=3):
    """Değişen piksellerin kutusuyla (x0, y0, x1, y1) kesişen en küçük öğeler: önce kutunun büyük kısmını kaplayanlar."""
    x0, y0, x1, y1 = kutu
    adaylar = {}
    for liste in listeler:
        for o in liste or []:
            x, y, w, h = o['r']
            kx, ky = max(0, min(x1, x + w) - max(x0, x)), max(0, min(y1, y + h) - max(y0, y))
            if kx * ky == 0:
                continue
            # Öğenin ne kadarı değişen alanda (küçük, tam içerde olan asıl nedendir) ve değişen alanın ne kadarını kaplıyor.
            puan = (kx * ky) / (w * h) + (kx * ky) / max(1, (x1 - x0) * (y1 - y0))
            anahtar = o['s'] + ('«' + o['t'] + '»' if o.get('t') else '')
            if puan > adaylar.get(anahtar, (0,))[0]:
                adaylar[anahtar] = (puan, w * h)
    return [a for a, _ in sorted(adaylar.items(), key=lambda kv: (-kv[1][0], kv[1][1]))[:en_cok]]


def fark_yuzde(a_yol, b_yol, fark_yol):
    fark_yuzde.kutu = None
    a, b = Image.open(a_yol).convert('RGB'), Image.open(b_yol).convert('RGB')
    if a.size != b.size:
        return 100.0
    f = ImageChops.difference(a, b).convert('L').point(lambda v: 255 if v > 16 else 0)
    yuzde = 100.0 * sum(f.histogram()[255:]) / (a.width * a.height)
    if yuzde > FARK_ESIK:
        kirmizi = Image.new('RGB', a.size, (230, 30, 30))
        Image.composite(kirmizi, b, f).save(fark_yol)
        fark_yuzde.kutu = f.getbbox()
    return round(yuzde, 2)


def cek(tarayici, ad, adres, maske, cikti, beklenen=()):
    sonuc = {}
    for gorunum, (w, h) in GENISLIK.items():
        c = tarayici.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, is_mobile=gorunum == 'telefon',
                                 has_touch=gorunum == 'telefon', reduced_motion='reduce', user_agent=UA, locale='tr-TR',
                                 timezone_id='Europe/Istanbul', bypass_csp=True)
        # bypass_csp: maske ve SAKIN stili add_style_tag ile satır içi eklenir; sitelerin style-src 'self' kuralı
        # bunu reddedip sayfayı "açılmadı" saydırıyordu (10 Aralık 2026). Yalnız ölçüm kabı içindir, siteyi değiştirmez.
        s = c.new_page()
        hatalar = []
        s.on('pageerror', lambda e: hatalar.append(str(e).splitlines()[0][:200]))
        # Beklenen konsol iletisi (beklenen.json) bulgu değildir; sayfa hatası (pageerror) her zaman bulgudur.
        s.on('console', lambda m: m.type == 'error' and not any(b in m.text for b in beklenen) and hatalar.append(m.text.splitlines()[0][:200]))
        kayit = {'hatalar': hatalar}
        try:
            y = s.goto(adres, wait_until='load', timeout=45000)
            kayit['durum'] = y.status if y else None
            try:
                s.wait_for_load_state('networkidle', timeout=15000)
            except Exception:
                pass
            s.add_style_tag(content=SAKIN + ''.join(f'{m}{{visibility:hidden!important}}' for m in maske))
            s.wait_for_timeout(1500)
            if gorunum == 'telefon':
                kayit['tasma'] = s.evaluate(TASMA_JS)
            else:
                kayit['etiket'] = s.evaluate(ETIKET_JS)
                kayit['adsiz'] = adsizlar(s)
            s.screenshot(path=str(cikti / f'{ad}-{gorunum}.png'))
            try:
                (cikti / f'{ad}-{gorunum}.json').write_text(json.dumps(s.evaluate(OGELER_JS), ensure_ascii=False), encoding='utf-8')
            except Exception:
                pass
        except Exception as e:
            kayit['acilmadi'] = f'{type(e).__name__}: {str(e).splitlines()[0][:160]}'
        c.close()
        sonuc[gorunum] = kayit
    return sonuc


def alan_metni(onceki, cikti, ad, gorunum, kutu):
    """Bulgu satırına eklenecek yer: değişen piksellerin kutusu ve kesişen öğeler (önceki ve bugünkü çekimden)."""
    if not kutu:
        return ''
    oku = lambda d: json.loads((d / f'{ad}-{gorunum}.json').read_text(encoding='utf-8')) if (d / f'{ad}-{gorunum}.json').exists() else []
    x0, y0, x1, y1 = kutu
    ogeler = degisen_ogeler(kutu, oku(onceki), oku(cikti))
    return f'; değişen alan x={x0} y={y0} {x1 - x0}×{y1 - y0} px' + (f'; öğe: {", ".join(ogeler)}' if ogeler else '')


def main():
    siteler = json.load(open(sys.argv[1], encoding='utf-8'))['siteler']
    try:
        izler = json.load(open(sys.argv[2]))
    except Exception:
        izler = {}
    onceki, cikti = pathlib.Path(sys.argv[3]), pathlib.Path(sys.argv[4])
    cikti.mkdir(parents=True, exist_ok=True)
    try:
        durum = json.load(open(onceki / 'durum.json'))
    except Exception:
        durum = {}
    maske_yol = pathlib.Path(__file__).with_name('maske.json')
    maskeler = json.load(open(maske_yol, encoding='utf-8')) if maske_yol.exists() else {}
    # Test kendi deneme listesini verir (GORSEL_BEKLENEN); gerçek liste site düzeldikçe boşalabilir.
    beklenen_yol = pathlib.Path(os.environ.get('GORSEL_BEKLENEN') or pathlib.Path(__file__).with_name('beklenen.json'))
    beklenenler = json.load(open(beklenen_yol, encoding='utf-8')) if beklenen_yol.exists() else {}
    etiket_yol = pathlib.Path(os.environ.get('GORSEL_ETIKET') or pathlib.Path(__file__).with_name('etiket.json'))
    istisna = {k: v for k, v in json.load(open(etiket_yol, encoding='utf-8')).items() if not k.startswith('_')} if etiket_yol.exists() else {}
    yeni_durum, bulgular, gozden, satirlar = {}, [], [], []
    with sync_playwright() as p:
        t = p.chromium.launch()
        for ad, adres, *_ in siteler:
            r = cek(t, ad, adres, maskeler.get(ad, []), cikti, tuple(beklenenler.get(ad, [])))
            iz, eski = izler.get(ad), durum.get(ad, {})
            ayni_yayin = iz is not None and iz == eski.get('iz')
            yd = {'iz': iz}
            for gorunum, k in r.items():
                etiket = f'{ad} ({gorunum})'
                if k.get('acilmadi'):
                    bulgular.append(f'{etiket}: açılmadı: {k["acilmadi"]}')
                    continue
                if k.get('durum') and k['durum'] >= 400:
                    bulgular.append(f'{etiket}: HTTP {k["durum"]}')
                if k.get('tasma'):
                    tm = k['tasma']
                    bulgular.append(f'{etiket}: yatay taşma {tm["genislik"]} px > {tm["ekran"]} px; taşan: {", ".join(tm["tasan"]) or "?"}')
                eksik = [e for e, var in (k.get('etiket') or {}).items() if not var and e not in istisna.get(ad, [])]
                if eksik:
                    bulgular.append(f'{etiket}: çalışan sayfada etiket yok: {", ".join(eksik)} (meta description / og:title)')
                for a in k.get('adsiz') or []:
                    bulgular.append(f'{etiket}: erişilebilir adı boş {a}')
                for h in dict.fromkeys(k['hatalar']):
                    bulgular.append(f'{etiket}: konsol hatası: {h}')
                once, simdi = onceki / f'{ad}-{gorunum}.png', cikti / f'{ad}-{gorunum}.png'
                fark = fark_yuzde(once, simdi, cikti / f'{ad}-{gorunum}-fark.png') if once.exists() else None
                say = 0
                if fark is not None and fark > FARK_ESIK:
                    nerede = alan_metni(onceki, cikti, ad, gorunum, getattr(fark_yuzde, 'kutu', None))
                    if ayni_yayin:
                        say = eski.get(gorunum, 0) + 1
                        (bulgular if say >= 2 else gozden).append(
                            f'{etiket}: yayın değişmeden ilk ekran %{fark} değişti' + (f' ({say}. koşu üst üste)' if say >= 2 else ' (izleniyor)') + nerede)
                    else:
                        gozden.append(f'{etiket}: yeni yayın, ilk ekran %{fark} değişti: fark görüntüsüne bak' + nerede)
                yd[gorunum] = say
                satirlar.append(f'| {ad} | {gorunum} | {"–" if fark is None else "%" + str(fark)} | {len(k["hatalar"])} | {"var" if k.get("tasma") else "–"} |')
            yeni_durum[ad] = yd
        t.close()
    json.dump(yeni_durum, open(cikti / 'durum.json', 'w'), indent=1)
    # Taban borcu (araclar/portfoy/taban.py, 25 Aralık 2026): kural sıkılaşınca bulunan, sahibi ve son tarihi belli bulgu
    # işi kırmızı yapmaz, ayrı bölümde yazılır; süresi dolan borç yine bulgudur.
    borc = []
    try:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'portfoy'))
        import taban
        bulgular, borc = taban.gorsel_ayir(bulgular, taban.borc_oku())
    except ImportError:
        pass
    md = ['## Görsel fark testi', '', f'{len(siteler)} site × 2 görünüm. Bulgu: {len(bulgular)} · gözden geçir: {len(gozden)}', '']
    if bulgular:
        md += ['### Bulgular', ''] + [f'- {b}' for b in bulgular] + ['']
    if borc:
        md += ['### BORÇ (bilinen, kırmızı sayılmadı: araclar/portfoy/taban-borcu.json)', ''] + [f'- {b}' for b in borc] + ['']
    if gozden:
        md += ['### Gözden geçir (fark görüntüleri iş çıktısında: kırmızı = değişen piksel)', ''] + [f'- {g}' for g in gozden] + ['']
    md += ['| Site | Görünüm | Fark | Konsol hatası | Taşma |', '|---|---|---|---|---|'] + satirlar
    (cikti / 'ozet.md').write_text('\n'.join(md) + '\n', encoding='utf-8')
    json.dump({'bulgular': bulgular, 'gozden': gozden, 'borc': borc}, open(cikti / 'ozet.json', 'w'), ensure_ascii=False, indent=1)
    print('\n'.join(md))
    sys.exit(1 if bulgular else 0)


if __name__ == '__main__':
    main()
