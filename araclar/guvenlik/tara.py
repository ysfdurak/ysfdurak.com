#!/usr/bin/env python3
"""Portföy güvenlik taraması: bütün depolarda aynı temel güvenlik kurallarını denetler.

Neden: Her inceleme turunda tek tek yeni açık çıkıyordu. Bu betik bilinen bütün önlemleri her depoda aynı anda
arar; yeni bir proje de aynı listeyle başlar (docs/GUVENLIK_TEMELI.md). Haftalık GitHub Actions işi
(.github/workflows/guvenlik-taramasi.yml) depoları klonlayıp bu betiği çalıştırır.

Kullanım:
  python3 araclar/guvenlik/tara.py <depo-klasörü>...            # rapor (Markdown) yazar
  python3 araclar/guvenlik/tara.py --audit <depo-klasörü>...    # npm audit ve pip-audit de çalıştırır (ağ gerekir)
Not: dosya listesi `git ls-files`'tan gelir; yeni depoda dosyalar en az `git add` edilmiş olmalı.
  --beklenen=depolar.txt --atlanan=atlanan.txt   # kapsam: beklenen / taranan / atlanan ayrı yazılır
  --derleme   # varsayılan daldaki son Cloudflare derlemesi (Workers Builds) kırmızı mı? GitHub API, GITHUB_TOKEN ister
Çıkış kodu: 0 temiz · 1 YÜKSEK ya da orta bulgu · 2 tarama tamamlanamadı (depo atlandı ya da npm audit okunamadı;
bu durumda sonuç "temiz" sayılmaz ve açık issue kapatılmaz).
İstisnalar: araclar/guvenlik/istisnalar.json (her istisna gerekçesiyle).
"""
import datetime, json, os, re, subprocess, sys, time, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eski_karar  # noqa: E402  (aynı klasör)
from collections import Counter

BURASI = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(os.path.dirname(BURASI))  # ysfdurak.com deposunun kökü (şablonlar burada)
# docs/ORTAK_ARAYUZ.md: (yasak biçim, doğru biçim). Yalnız görünen metinde geçen, başka anlamı olmayan biçimler.
SOZLUK = [
    (r'>\s*Kaynak kodu\s*<|[\'"]Kaynak kodu[\'"]', 'Kaynak kod'),
    # "Sorun bildir" burada yasak değil: belirli bir içerikteki hatayı bildiren düğmenin ortak adı (araclar/portfoy/sozluk.json).
    # Genel görüş bağlantısı "Geri bildirim ver"dir; bu ayrımı sözlük denetimi (ortak-ad) yapar.
]


GUN_AY = re.compile(r"split\(['\"]-['\"]\)\.reverse\(\)\.join\(['\"]\.['\"]\)|slice\(8, ?10\)\}\.\$\{[\w.]+\.slice\(5, ?7\)|numFmt ?= ?['\"]dd\.mm\.yyyy|formatCode=\"dd\.mm\.yyyy|NumberFormat = \"dd\.mm\.yyyy|['\"]dd\.mm\.yyyy( hh:mm)?['\"]|strftime\(['\"]%d\.%m\.%Y")
AY_ADLI = re.compile(r"month: ?['\"]short['\"]|xlDate\(|d mmm yyyy|d MMM yyyy|'Jan', ?'Feb'|\"Jan\", ?\"Feb\"|OtoDF\(")
try:
    INGILIZCE = {k for k, v in json.load(open(os.path.join(KOK, 'araclar/portfoy/envanter.json'), encoding='utf-8'))['depolar'].items()
                 if (v.get('ingilizce') or {}).get('durum') == 'var'} - {'ysfdurak.com'}
    # Başka ülkede kurulabilecek çok kullanıcılı ürünler: İngilizcesi var, kuruma hazır, sunucusu var (kural: sabit-saat-dilimi).
    SAAT_AYARLI = {k for k, v in json.load(open(os.path.join(KOK, 'araclar/portfoy/envanter.json'), encoding='utf-8'))['depolar'].items()
                   if k in INGILIZCE and (v.get('kurum') or {}).get('durum') == 'hazir' and {'vps', 'worker'} & set(v.get('tur') or [])}
except (OSError, KeyError, ValueError):
    INGILIZCE, SAAT_AYARLI = set(), set()


def kopya_ozu(t):
    """Şablon ile kopyasını karşılaştırırken projeye özgü olması beklenen satırları dışarıda bırakır: yorum satırları
    (kopya kendi kaynağını ve kullanımını yazar) ve VARSAYILAN_* sabitleri (ör. yedek.mjs'teki veritabanı adı)."""
    ozu = []
    for s in t.splitlines():
        y = s.strip()
        if not y or y.startswith(('//', '#', '*', '/*')) or re.match(r'(const|let|var)?\s*VARSAYILAN_[A-Z_]+\s*=', y):
            continue
        ozu.append(y)
    return ozu


KOPYA_SURESI = 7  # gün
ONCELIKLI = {'csv-formul', 'npm-audit', 'pip-audit', 'gizli-anahtar'}   # orta olsa da raporun başında


def kopyalar(d, F, depo):
    """Depodaki ortak şablon kopyaları: (dosya, şablonun adı, şablonun yolu). Kopya ilk beş satırında kaynağını yazar."""
    for f in F:
        if f.startswith(tuple(a for a in ATLA if a != 'lib/')) or not f.endswith(('.js', '.mjs', '.cjs', '.py')) or depo == 'ysfdurak.com':
            continue
        bas = '\n'.join(oku(os.path.join(d, f)).splitlines()[:5])
        m = re.search(r'Kaynak:\s*ysfdurak\.com/((?:sablonlar|araclar/i18n)/[A-Za-z0-9_./-]*[A-Za-z0-9_])', bas)   # ortak çeviri kopyaları da
        if not m:
            continue
        kaynak = os.path.join(KOK, m.group(1))
        if os.path.isdir(kaynak):
            kaynak = os.path.join(kaynak, os.path.basename(f))
        if os.path.isfile(kaynak):
            yield f, m.group(1), kaynak


def _git(*a):
    r = subprocess.run(['git', '-C', KOK, *a], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ''


def kopya_gecikme(kaynak, kopya):
    """Kopya kaç gündür eski: kopyayla aynı olan son şablon sürümünden SONRAKİ ilk değişiklikten bugüne. Şablon sık değişince
    süre sıfırlanmasın diye son değişiklik günü kullanılmaz. Geçmiş yoksa (sığ klon) ya da kopya hiçbir sürüme uymuyorsa
    (elle değiştirilmiş) None: süre söylenmez, bulgu yine kalır."""
    if _git('rev-parse', '--is-shallow-repository').strip() != 'false':
        return None
    yol, ozu, sonraki = os.path.relpath(kaynak, KOK), kopya_ozu(kopya), None
    for satir in _git('log', '-60', '--format=%H %ct', '--', yol).splitlines():
        sha, zaman = satir.split()
        if kopya_ozu(_git('show', f'{sha}:{yol}')) == ozu:
            return None if sonraki is None else int((time.time() - sonraki) // 86400)
        sonraki = int(zaman)
    return None


ISTISNA = json.load(open(os.path.join(BURASI, 'istisnalar.json'), encoding='utf-8'))
SIRA = ['YÜKSEK', 'orta', 'düşük', 'bilgi']
SECRET = re.compile(r'(sk-ant-api[0-9A-Za-z_-]{20,}|(?<![A-Za-z0-9+/=])AKIA[0-9A-Z]{16}(?![A-Za-z0-9+/=])|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|'
                    r'-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----|xox[bp]-[A-Za-z0-9-]{10,}|AIza[0-9A-Za-z_-]{35})')
SORU_SIK = re.compile(r'''["']?\b(?:options|secenekler|siklar|choices|o)["']?\s*:\s*\[\s*(?:\{[^{}]{0,400}?\b(?:text|metin)["']?\s*:|["'`])''')
SORU_DOGRU = re.compile(r'''["']?\b(?:correct|dogru|answer|cevap|score|a)["']?\s*:\s*(?:\d|true)''')
ATLA = ('node_modules/', 'vendor/', 'lib/', 'dist/', 'scratchpad')
IKILI = ('.min.js', '.whl', '.png', '.jpg', '.jpeg', '.gif', '.webp', '.mp4', '.woff2', '.woff', '.ttf', '.xlsx', '.pdf', '.b64.txt', '.ico', '.zip', '.vzetud', '.db', '.sqlite')


def oku(p):
    try:
        return open(p, encoding='utf-8', errors='ignore').read()
    except OSError:
        return ''


def yorum_satirsiz(t, f=''):
    """Bütünü yorum olan satırları atar (satır sonundaki yorum kalır: emin olunmayan satır denetimde kalsın). Ölçüm adresi
    kuralları bunu kullanır: ağ isteği göndermeyen geri-bildirim.js, adresi yalnız başlık yorumunda andığı için dokuz projede
    YÜKSEK alarm veriyordu (15 Aralık 2026)."""
    isaret = ('#',) if f.endswith('.py') else ('//', '*', '/*', '<!--')
    return '\n'.join(s for s in t.splitlines() if not (s.strip().startswith(isaret) and not re.search(r'(\*/|-->)\s*\S', s)))


def jsonc_coz(t):
    """wrangler.jsonc: dize içindeki "//" korunarak yorumlar ve sondaki virgüller atılır; çözülemezse None."""
    o, i, n, dizede = [], 0, len(t), False
    while i < n:
        c = t[i]
        if dizede:
            o.append(c)
            if c == '\\' and i + 1 < n:
                o.append(t[i + 1]); i += 1
            elif c == '"':
                dizede = False
        elif c == '"':
            dizede = True; o.append(c)
        elif t.startswith('//', i):
            while i < n and t[i] != '\n':
                i += 1
            continue
        elif t.startswith('/*', i):
            j = t.find('*/', i + 2)
            i = n if j < 0 else j + 2
            continue
        else:
            o.append(c)
        i += 1
    try:
        return json.loads(re.sub(r',(\s*[}\]])', r'\1', ''.join(o)))
    except ValueError:
        return None


BAGLAMA = ('d1_databases', 'r2_buckets', 'kv_namespaces')
DIS_ADRES = re.compile(r'(OLCUM_URL|_PUBLIC_URL|_BILDIRIM_URL|_SURUM_URL)$')


def onizleme_sorunlari(w):
    """Hata defteri "Önizleme derlemesi üretim ayarını devraldı" (İvme #42). Ayarı ya da bağlaması olan her ortam
    (kök ve env.*) kendi "previews" bölümünü açıkça yazar: üretim değişkenlerinin hepsi orada yeniden verilir,
    veritabanı/kova üretimle paylaşılmaz, ölçüm ve dış bildirim adresleri boş kalır."""
    sorun = []
    ortamlar = [('kök', w)] + [(f'env.{k}', v) for k, v in (w.get('env') or {}).items() if isinstance(v, dict)]
    for ad, o in ortamlar:
        degisken = o.get('vars') or {}
        bagli = [b for b in BAGLAMA if o.get(b)]
        if not degisken and not bagli:
            continue
        p = o.get('previews')
        if not isinstance(p, dict):
            sorun.append(f'{ad}: "previews" bölümü yok; önizleme bu ortamın ayarını açıkça yazmalı')
            continue
        eksik = sorted(set(degisken) - set(p.get('vars') or {}))
        if eksik:
            sorun.append(f'{ad}: önizlemede yazılmayan değişken: {", ".join(eksik)}')
        for b in BAGLAMA:
            uretim = {x.get('database_name') or x.get('bucket_name') or x.get('id') for x in o.get(b) or [] if isinstance(x, dict)}
            if not o.get(b):
                continue
            if not p.get(b):
                sorun.append(f'{ad}: önizlemede {b} yok; üretim bağlaması devralınabilir')
                continue
            ortak = uretim & {x.get('database_name') or x.get('bucket_name') or x.get('id') for x in p[b] if isinstance(x, dict)}
            if ortak - {None}:
                sorun.append(f'{ad}: önizleme üretimle aynı {b} kullanıyor: {", ".join(sorted(ortak - {None}))}')
        for k, v in (p.get('vars') or {}).items():
            if DIS_ADRES.search(k) and str(v).strip():
                sorun.append(f'{ad}: önizlemede {k} dolu; ölçüm/dış bildirim önizlemeden gitmemeli')
    return sorun


def dosyalar(d):
    r = subprocess.run(['git', 'ls-files'], cwd=d, capture_output=True, text=True)
    return [f for f in r.stdout.split('\n') if f]


SURESI_DOLAN = []  # (depo, kural, yer, bitis): bitişi geçmiş istisna artık korumaz, bulgu olur (Aralık 2026)


def eski_kosu_surer(t):
    """PR'da koşan iş akışında eşzamanlılık ayarı hiç yok ve işlerden biri 5 dakikadan uzun sürebilir mi?"""
    if not re.search(r'^  pull_request:|^on:.*\bpull_request\b', t, re.M) or re.search(r'^(    )?concurrency:', t, re.M):
        return False
    sure = [int(x) for x in re.findall(r'^    timeout-minutes:\s*(\d+)', t, re.M)]
    return not sure or max(sure) > 5


def sinirsiz_isler(t):
    """Süre sınırı olmayan ya da 20 dakikayı gerekçesiz aşan işler. Gerekçe aynı satırda: timeout-minutes: 45   # neden: ..."""
    m = re.search(r'^jobs:.*\n', t, re.M)
    sonuc = []
    for b in re.split(r'(?m)^(?=  [\w-]+:[ \t]*(?:#.*)?$)', t[m.end():] if m else ''):
        ad = re.match(r'  ([\w-]+):', b)
        if not ad or re.search(r'^    uses:', b, re.M):   # ortak iş akışını çağıran işin sınırı çağrılanda durur
            continue
        s = re.search(r'^    timeout-minutes:[ \t]*(\S+)(.*)$', b, re.M)
        if len(re.findall(r'^    timeout-minutes:', b, re.M)) > 1:   # aynı anahtar iki kez: GitHub iş akışını hiç başlatmaz
            sonuc.append((ad[1], 'iki kez yazılmış'))
            continue
        if not s:
            sonuc.append((ad[1], 'yok'))
        elif s[1].isdigit() and int(s[1]) > 20 and not re.search(r'#\s*neden:\s*\S', s[2]):
            sonuc.append((ad[1], f'{s[1]} dk'))
    return sonuc


def cift_kosu(t):
    """İş akışı aynı PR commit'inde hem push hem pull_request ile mi koşuyor? push yalnız ana dala, etikete ya da dosya yoluna bağlıysa koşmaz."""
    m = re.search(r'^on:[ \t]*(.*)\n((?:[ \t]+.*\n|[ \t]*#.*\n|\n)*)', t + '\n', re.M)
    if not m:
        return False
    if m[1].strip().startswith('['):
        return bool(re.search(r'\bpush\b', m[1]) and re.search(r'\bpull_request\b', m[1]))
    if not re.search(r'^  pull_request:', m[2], re.M):
        return False
    p = re.search(r'^  push:.*\n((?:    .*\n|\n)*)', m[2], re.M)
    return bool(p) and not re.search(r'^    (branches|tags):', p[1], re.M) and 'branches: ' not in p[0]


def olu_etiket_adimi(t):
    """refs/tags koşullu adım var ama push yalnız dalları dinliyor: etiket açılınca iş akışı hiç başlamaz, paket üretilmez."""
    if not re.search(r"\bif:.*refs/tags/", t):
        return False
    m = re.search(r'^on:[ \t]*\n((?:[ \t]+.*\n|[ \t]*#.*\n|\n)*)', t + '\n', re.M)
    if not m or re.search(r'^  (release|create|workflow_call):', m[1], re.M):
        return False
    p = re.search(r'^  push:.*\n((?:    .*\n|\n)*)', m[1], re.M)
    if not p:
        return True
    return 'tags:' not in p[0] and bool(re.search(r'^    branches', p[1], re.M) or 'branches: ' in p[0])


# --- Sessiz yeşil (hata defteri "Denetim kanıtını bulamayınca yeşil kalıyordu", 25 Aralık 2026): bir CI denetimi beklediği
# kanıtı (çıkış kodu, kod dosyası, test, rapor) bulamazsa KIRMIZI olmalı. Pusula sunucuda.sh ve ortak yük testi calistir.sh'de
# `set -e` altında arka plan alt kabuğu düşünce kod dosyası yazılmadı, sınır "dosya varsa bak" dediği için iş yeşil kaldı;
# komşu senaryolar aylarca 0 adım attı. Burada yalnız kesin tanımlanan biçimler var (yanlış alarm vermesin):
_TEST_KOMUTU = (r'(?:\bpytest\b|\bunittest\b|node\s+(?:--\S+\s+)*--test\b|\bnpm\s+(?:run\s+)?test\b|\bplaywright\s+test\b|\bvitest\b|\bjest\b'
                r'|[\w./-]*(?:test|kontrol|denetim|sinir|ekran_testleri|hoyrat|ajan)[\w.-]*\.(?:py|sh|mjs|cjs|js)\b)')
_BORU_SOL = re.compile(r'(?:^|&&|;)\s*(?:[A-Z_][A-Z0-9_]*=\S*\s+)*(?:python3?|node|npm|npx|pnpm|yarn|pytest|bash|sh|k6|make|uv|\./)\b[^|]*?(?<!\|)\|(?!\|)\s*(tee|tail|head|sed|cut|sort|uniq|grep\s+-v)\b')
_NODE_SECENEK_DEGERLI = {'--import', '--require', '-r', '--test-reporter', '--test-reporter-destination', '--test-name-pattern',
                         '--test-skip-pattern', '--test-concurrency', '--test-timeout', '--loader', '--experimental-loader', '--env-file'}
_NODE_VARSAYILAN = [r'(?:.*/)?[^/]*[._-]test\.(?:c|m)?js', r'(?:.*/)?test-[^/]*\.(?:c|m)?js', r'(?:.*/)?test\.(?:c|m)?js', r'(?:.*/)?test/.*\.(?:c|m)?js']


def _glob_re(desen):
    """node --test glob'u (*, **, ?, {a,b}) → düzenli ifade; '*' klasör sınırını geçmez."""
    r, i = '', 0
    while i < len(desen):
        c = desen[i]
        if desen.startswith('**/', i):
            r, i = r + '(?:.*/)?', i + 3
            continue
        if desen.startswith('**', i):
            r, i = r + '.*', i + 2
            continue
        if c == '*':
            r += '[^/]*'
        elif c == '?':
            r += '[^/]'
        elif c == '{':
            j = desen.find('}', i)
            if j < 0:
                r += re.escape(c)
            else:
                r += '(?:' + '|'.join(re.escape(x) for x in desen[i + 1:j].split(',')) + ')'
                i = j
        else:
            r += re.escape(c)
        i += 1
    return r


def _node_test_bos(komut, F, klasor=''):
    """`node --test` bu depoda hiç test dosyası bulmaz mı? Bulamazsa 0 testle yeşil çıkar (Node 22+). Eşleşmeyen glob ya da
    argümansız --test ve varsayılan desenlere uyan dosya yok. Çalışma klasörü bilinmeyebilir: desen herhangi bir alt klasörden
    eşleşiyorsa eşleşmiş sayılır (yanlış alarm yerine kaçırma)."""
    m = re.search(r'\bnode\s+((?:\S+\s+)*?)--test(?:\s|$)(.*)', komut)
    if not m or '--test-' in m.group(1):
        return None
    belirtec, atla, globlar, arguman = re.split(r'\s+', re.split(r'\s(?:&&|\|\||;|\|)\s|[;|]', m.group(2))[0].strip()), False, [], False
    for t in belirtec:
        if not t:
            continue
        if atla:
            atla = False
            continue
        if t.startswith('-'):
            atla = t in _NODE_SECENEK_DEGERLI
            continue
        if t.startswith('$'):
            return None   # değişkenle verilen yol: denetlenemez
        arguman = True
        t = t.strip('"\'')
        if any(c in t for c in '*?{'):
            globlar.append(t)
    adaylar = [f for f in F if not f.startswith(ATLA) and 'node_modules/' not in f]
    if not arguman:
        return None if any(re.fullmatch(d, f) for d in _NODE_VARSAYILAN for f in adaylar) else 'argümansız `node --test` hiç test dosyası bulmuyor'
    for g in globlar:
        g = os.path.normpath(os.path.join(klasor, g)) if klasor else g
        g = re.sub(r'^(\./)+', '', g)
        if g.startswith('../'):
            g = re.sub(r'^(\.\./)+', '', g)
        if not any(re.fullmatch(r'(?:.*/)?' + _glob_re(g), f) for f in adaylar):
            return f'`node --test {g}` deseni hiçbir dosyaya uymuyor'
    return None


def _run_bloklari(t):
    """İş akışındaki run: blokları: (ilk satır no, metin, adımda/işte/iş akışında shell: var mı)."""
    satir = t.split('\n')
    genel_kabuk = False   # iş akışı ya da iş düzeyinde defaults: run: shell:
    for i, s in enumerate(satir):
        if re.match(r'^ *defaults:\s*$', s):
            g = len(s) - len(s.lstrip())
            for s2 in satir[i + 1:]:
                if s2.strip() and len(s2) - len(s2.lstrip()) <= g:
                    break
                genel_kabuk = genel_kabuk or bool(re.match(r'^\s*shell:', s2))
    out = []
    for i, s in enumerate(satir):
        m = re.match(r'^(\s*)(-\s+)?run:\s*(.*)$', s)
        if not m:
            continue
        girinti = len(m.group(1)) + len(m.group(2) or '')
        if m.group(3).strip() in ('|', '>', '|-', '>-', '|+'):
            govde = []
            for s2 in satir[i + 1:]:
                if s2.strip() and len(s2) - len(s2.lstrip()) <= girinti:
                    break
                govde.append(s2)
            metin = '\n'.join(govde)
        else:
            metin = m.group(3)
        # Adımın sınırları: geriye "- " ile başlayan satıra, ileriye bir sonraki adıma kadar
        bas = i
        while bas > 0 and not re.match(r'^\s*-\s', satir[bas]):
            bas -= 1
        adim_gir = len(satir[bas]) - len(satir[bas].lstrip())
        son = i + 1
        while son < len(satir) and not (satir[son].strip() and len(satir[son]) - len(satir[son].lstrip()) <= adim_gir):
            son += 1
        kabuk = genel_kabuk or any(re.match(r'^\s*shell:', x) for x in satir[bas:son])
        out.append((i + 1, metin, kabuk))
    return out


def _kod_dosyasi_kosullu(metin):
    """`[ -f kod.txt ] && [ "$(cat kod.txt)" != 0 ]`: dosya yazılmadıysa (düşen alt kabuk) koşul yanlış, denetim geçer."""
    return [m for m in re.finditer(r'\[\s+-[fse]\s+("?)([^\s"\]]+)\1\s*\]\s*&&\s*\[\s*"?\$\(\s*cat\s+"?([^\s")]+)', metin) if m.group(2) == m.group(3)]


def sessiz_yesil(F, oku_):
    """CI'ın kanıtsız yeşil kalabileceği kesin biçimler: [(mesaj, yer)]. Ayrıntı yukarıdaki açıklamada ve test_tara.py SessizYesil."""
    out = []

    def ekle(mesaj, yer, ornek):
        ornek = re.sub(r'\s+', ' ', ornek.strip())[:90]
        out.append((f'{mesaj}: `{ornek}`', yer))

    for f in F:
        if f.startswith(ATLA) or 'node_modules/' in f:
            continue
        is_akisi = f.startswith('.github/workflows/') and f.endswith(('.yml', '.yaml'))
        kabuk = f.endswith('.sh')
        paket = os.path.basename(f) == 'package.json'
        betik = f.endswith(('.mjs', '.cjs', '.js', '.py')) and bool(re.search(r'(^|/)(tools|scripts|araclar|tests?|testler)/', f)) \
            and not f.endswith('.min.js') and not TEST_DOSYASI.search(f) and not f.startswith('araclar/guvenlik/')
        if not (is_akisi or kabuk or paket or betik):
            continue
        t = oku_(f)
        # 6) Denetim betiği kanıtı bulamayınca "atlandı" deyip 0 ile çıkıyor (Duruş/İngilizce/Sırdaş sw-kontrol.mjs: taban
        # commit bulunamazsa önbellek adı denetimi atlanıyordu). Kanıt yoksa denetim kırmızı biter.
        if (betik or kabuk) and re.search(r'atlan|skipp', t, re.I):
            for s in t.split('\n'):
                if re.search(r'(denetim|kontrol|test|check)\w*\W[^\n]{0,30}(atland|atlanıyor|atlanacak|skipped|skipping)', s, re.I) \
                        and re.search(r'process\.exit\(\s*0\s*\)|sys\.exit\(\s*0?\s*\)|\bexit\s+0\b|\breturn\s+0\s*$', s):
                    ekle('Denetim kanıtı bulamayınca "atlandı" deyip 0 ile çıkıyor: kanıt yoksa kırmızı bitmeli', f, s)
        if betik:
            continue
        if is_akisi:
            for no, metin, kabuk_var in _run_bloklari(t):
                arti_e = not re.search(r'^\s*set\s+\+e\b', metin, re.M)
                for s in metin.split('\n'):
                    if re.match(r'\s*#', s):
                        continue
                    # 1) Varsayılan kabuk (bash -e, pipefail YOK): "test | tee log" testin çıkış kodunu yutar
                    if not kabuk_var and _BORU_SOL.search(s) and not re.search(r'pipefail|PIPESTATUS', metin):
                        ekle("Boru hattı denetimin çıkış kodunu yutuyor (Actions varsayılan kabuğunda pipefail yok): `set -o pipefail` yaz", f, s)
                    # 2) Test/denetim komutu || true: başarısızlık hiç görünmez
                    if re.search(_TEST_KOMUTU + r'[^|#]*\|\|\s*(?:true\b|:\s*(?:$|[;#)])|exit\s+0\b|echo\b)', s) and not re.search(r'\|\|\s*\w+=\$\?', s):
                        ekle('Test/denetim komutunun hatası `|| true` ile yutuluyor', f, s)
                    # 3) set -e altında $? dosyaya: komut düşerse bu satır koşmaz, kod dosyası hiç yazılmaz
                    if arti_e and re.search(r'echo\s+"?\$\?"?\s*>', s):
                        ekle('`set -e` altında `echo $? >`: komut düşerse kod dosyası yazılmaz; `kod=0; komut || kod=$?` kullan', f, s)
                    r = _node_test_bos(s, F)
                    if r:
                        ekle(f'{r}: 0 testle yeşil geçer', f, s)
                for m in _kod_dosyasi_kosullu(metin):
                    ekle('Kod dosyası yoksa denetim sessizce geçiyor: dosyanın yokluğu da hata sayılmalı', f, m.group(0))
            # 4) İş düzeyinde continue-on-error: true her sonucu yeşil yapar; adım düzeyindeyse sonra sonucu okuyan adım olmalı
            for m in re.finditer(r'^( *)(?:- +)?continue-on-error:\s*true\b', t, re.M):
                gir = len(m.group(1))
                kalan = t[m.end():]
                is_sonu = re.search(r'^ {0,2}\S', kalan, re.M)   # sonraki iş (2 boşluk) ya da üst düzey anahtar
                govde = kalan[:is_sonu.start()] if is_sonu else kalan
                if gir <= 4:
                    ekle('İş düzeyinde `continue-on-error: true`: iş ne olursa olsun yeşil', f, m.group(0))
                elif not re.search(r'\b(always|failure)\(\)|\.outcome\b|\.conclusion\b', govde):
                    ekle('Adım `continue-on-error: true` ama sonra sonucunu okuyan (always()/outcome) adım yok', f, m.group(0))
            # 5) PR'da github.event.before önceki itmedir (taban değil): denetim yalnız son itmeye bakar, zorla itmede taban kaybolur
            for m in re.finditer(r'github\.event\.before\s*\|\|\s*github\.event\.pull_request\.base\.sha', t):
                ekle("PR'da `github.event.before` önceki itmedir, taban değil: önce `github.event.pull_request.base.sha` yaz", f, m.group(0))
        if kabuk:
            if re.search(r'^\s*set\s+-[a-z]*e', t, re.M) and not re.search(r'^\s*set\s+\+e\b', t, re.M):
                for s in t.split('\n'):
                    if not re.match(r'\s*#', s) and re.search(r'echo\s+"?\$\?"?\s*>', s):
                        ekle('`set -e` altında `echo $? >`: komut düşerse kod dosyası yazılmaz; `kod=0; komut || kod=$?` kullan', f, s)
            for m in _kod_dosyasi_kosullu(t):
                ekle('Kod dosyası yoksa denetim sessizce geçiyor: dosyanın yokluğu da hata sayılmalı', f, m.group(0))
        if paket:
            try:
                betikler = (json.loads(t) or {}).get('scripts') or {}
            except ValueError:
                betikler = {}
            for ad, komut in betikler.items():
                if not isinstance(komut, str):
                    continue
                if re.search(r'--passWithNoTests|--pass-with-no-tests', komut):
                    ekle('Test koşucusu 0 testle geçecek biçimde ayarlı (passWithNoTests)', f, f'{ad}: {komut}')
                r = _node_test_bos(komut, F, os.path.dirname(f))
                if r:
                    ekle(f'{r}: 0 testle yeşil geçer', f, f'{ad}: {komut}')
        if is_akisi and re.search(r'--passWithNoTests|--pass-with-no-tests', t):
            ekle('Test koşucusu 0 testle geçecek biçimde ayarlı (passWithNoTests)', f, 'passWithNoTests')
    return out


def istisna_mi(depo, kural, yer, bugun=None):
    """Bitiş tarihi ('bitis') olan istisna yalnız o güne kadar geçerlidir; tarihi geçince kural yeniden bulgu verir ve
    raporda 'süresi dolan istisna' satırı çıkar. Böylece kabul edilen her risk belli aralıkla yeniden değerlendirilir."""
    bugun = bugun or datetime.date.today().isoformat()
    for i in ISTISNA.get(depo, []) + ISTISNA.get('*', []):
        if i['kural'] == kural and re.search(i.get('yer', '.*'), yer or ''):
            if i.get('bitis') and i['bitis'] < bugun:
                if (depo, kural, i.get('yer', ''), i['bitis']) not in SURESI_DOLAN:
                    SURESI_DOLAN.append((depo, kural, i.get('yer', ''), i['bitis']))
                continue
            return True
    return False


def kabul_edilen_danismalar(depo, yer, bugun=None):
    """npm audit için danışma (GHSA) düzeyinde istisna: {"kural": "npm-audit-danisma", "yer": "...", "danisma": [...],
    "bitis": "YYYY-AA-GG", "neden": "..."}. Dosya düzeyindeki istisnadan farkı: aynı dosyada çıkan YENİ bir açık yine
    bulgu olur. Bitiş tarihi geçince istisna düşer, açık yeniden görünür (karar yeniden verilsin)."""
    import datetime
    bugun = bugun or datetime.date.today().isoformat()
    kabul = set()
    for i in ISTISNA.get(depo, []):
        if i['kural'] == 'npm-audit-danisma' and re.search(i.get('yer', '.*'), yer or '') and i.get('bitis', '9999') >= bugun:
            kabul.update(i.get('danisma', []))
    return kabul


def audit_say(vulns, kabul):
    """npm audit 'vulnerabilities' sözlüğünden önem başına sayı; kökündeki bütün danışmaları kabul edilmiş olanlar sayılmaz.
    Dolaylı açık (via yalnız paket adı) kendi kökündeki danışmalara göre değerlendirilir."""
    def kok(ad, gorulen=()):
        v = vulns.get(ad) or {}
        r = set()
        for x in v.get('via', []):
            if isinstance(x, dict):
                r.add((x.get('url') or str(x.get('source'))).rstrip('/').split('/')[-1])
            elif x not in gorulen:
                r |= kok(x, gorulen + (ad,))
        return r
    say = Counter()
    for ad, v in vulns.items():
        k = kok(ad)
        if k and k <= kabul:
            continue
        say[v.get('severity')] += 1
    return say


def audit_komutu(lock, dockerfilelar):
    """Paket denetiminin komutu. Geliştirme paketleri normalde sayılmaz; ama imaj derleme aşamasının node_modules'unu
    olduğu gibi alıyorsa kuruma giderler ve sayılırlar (İvme 2.0.2: ws açığı yalnız imajdaydı, 17 Aralık 2026)."""
    tam = any(re.search(r'COPY --from=\S+ \S*node_modules', t) and not re.search(r'--omit=dev|--prod\b|\bprune\b', t)
              for t in dockerfilelar)
    if lock.endswith('pnpm-lock.yaml'):
        return ['npx', '--yes', 'pnpm', 'audit', '--json'] + ([] if tam else ['--prod'])
    return ['npm', 'audit', '--json'] + ([] if tam else ['--omit=dev'])


OLCUM = os.path.join(BURASI, '..', '..', 'sunucu', 'olcum')
KAPSAM = json.load(open(os.path.join(OLCUM, 'kapsam.json'), encoding='utf-8'))
PROJELER = {k for k in json.load(open(os.path.join(OLCUM, 'projeler.json'), encoding='utf-8')) if not k.startswith('_')}

EKSIK = []  # (depo, dosya, neden): denetimi tamamlanamayanlar


TEST_DOSYASI = re.compile(r'(^|/)(test_[^/]+\.(py|sh)|[^/]+[._-]test\.(py|mjs|cjs|js|ts|sh))$')


def kosmayan_testler(d, F):
    """İş akışlarından başlayıp çağrılan betikleri izler; test dosyası adıyla, klasörüyle ya da toplu koşucuyla anılmalı."""
    metin = '\n'.join(oku(os.path.join(d, f)) for f in F if f.startswith('.github/workflows/') or os.path.basename(f) in ('package.json', 'Makefile'))
    if '.github/workflows/' not in '\n'.join(F):
        return []   # CI'ı olmayan depo başka kuralın konusu
    for _ in range(3):   # iş akışı → betik → betiğin çağırdığı
        yeni = [f for f in F if f.endswith(('.sh', '.py', '.mjs', '.js', '.ps1')) and len(os.path.basename(f)) > 6
                and os.path.basename(f) in metin and f'\0{f}\0' not in metin]
        if not yeni:
            break
        metin += ''.join(f'\0{f}\0\n' + oku(os.path.join(d, f)) for f in yeni)
    bos = []
    for f in F:
        if not TEST_DOSYASI.search(f) or f.startswith(ATLA) or 'node_modules/' in f:
            continue
        ad, klasor = os.path.basename(f), os.path.dirname(f)
        toplu = r'pytest|unittest discover|[Ll]oader(?:\(\))?\.discover\(' if f.endswith('.py') else r'vitest|jest|playwright test' if f.endswith(('.ts', '.js', '.mjs', '.cjs')) else r'(?!)'
        son = re.escape(klasor.split('/')[-1]) if klasor else r'\.'
        if ad not in metin and not re.search(toplu, metin) and not re.search(rf'--test(\s+[^\s"]+)*\s+"?\'?(\./)?([\w./-]*/)?{son}/?(\*|["\s\']|$)|--test\s*["\n&]', metin) \
                and not re.search(rf'{son}/[\w.-]*\*[\w.*-]*', metin):
            bos.append(f)
        elif f.endswith('.py') and not re.search(r'unittest|pytest|globals\(\)|vars\(\)', (ic := oku(os.path.join(d, f)))) and not re.search(r'pytest', metin):
            bos += [f'{f}:{x}' for x in re.findall(r'^def (test_\w+)', ic, re.M) if len(re.findall(rf'\b{x}\b', ic)) == 1]   # elle tutulan listeye yazılmamış
    return bos


def eksik_ortak_betikler(metin):
    """Sayfa, betiğinin kullandığı ortak parçayı (OrtakMetin, OrtakZaman, IceAktarma…) yüklemiyor mu?
    23 Aralık 2026: Arıza Defteri'nde ortak dosyalar yalnız index.html'e eklenmişti; tanimlar.html "OrtakMetin is not defined"
    ile boş açılıyordu ve hiçbir test o sayfadaki listeye bakmıyordu. (sayfa, betik, ad) üçlüleri döner."""
    AD = r'(?:Ortak[A-Z]\w+|IceAktarma)'
    tanim = {f: set(re.findall(rf'(?:root|self|window|globalThis|kok)\.({AD})\s*=(?!=)', s))
             | set(re.findall(rf'^(?:var|const|let)\s+({AD})\s*=', s, re.M)) for f, s in metin.items() if f.endswith('.js')}
    out = []
    for h, s in metin.items():
        if not h.endswith('.html'):
            continue
        yuklenen = []
        for src in re.findall(r'<script\b[^>]*\bsrc=["\']([^"\'?#]+)', s):
            if re.match(r'(?:https?:)?//', src):
                continue
            kok = '' if src.startswith('/') else os.path.dirname(h)
            y = os.path.normpath(os.path.join(kok, src.lstrip('/')))
            if y not in metin and src.startswith('/'):   # yayın kökü depo kökü değilse (web/, public/)
                y = next((x for x in metin if x.endswith(src) and x.split('/')[0] == h.split('/')[0]), y)
            if y in metin:
                yuklenen.append(y)
        var = set().union(*(tanim.get(y, set()) for y in yuklenen)) if yuklenen else set()
        for y in yuklenen:
            for ad in sorted(set(re.findall(rf'(?<![\w.$\'"`-])({AD})\s*[.(\[]', yorum_satirsiz(metin[y], y)))):
                if ad not in var and not re.search(rf'typeof\s+{ad}\b', metin[y]):
                    out.append((h, y, ad))
    return out


SISTEM_YAZI = {'segoe ui', 'segoe ui emoji', 'segoe ui symbol', 'helvetica neue', 'helvetica', 'arial', 'times new roman', 'times',
               'courier new', 'courier', 'consolas', 'menlo', 'monaco', 'sf mono', 'sfmono-regular', 'sf pro text', 'sf pro display',
               'apple color emoji', 'noto color emoji', 'georgia', 'roboto', 'ubuntu', 'cantarell', 'noto sans', 'liberation sans',
               'liberation mono', 'dejavu sans', 'dejavu sans mono', 'cascadia code', 'cascadia mono', 'lucida console', 'ubuntu mono',
               'verdana', 'tahoma', 'trebuchet ms', 'calibri', 'cambria', 'oxygen', 'fira sans', 'droid sans', 'open sans',
               'android emoji', 'emojione color', 'twemoji mozilla', 'blinkmacsystemfont', '-apple-system'}


def sirali_engelleyen_betikler(metin):
    """<head>'de CSP meta satırından sonra gelen engelleyen (defer/async/module olmayan, src'li) betikler: [(sayfa, [src…])],
    yalnız iki ya da daha fazlası varsa. 1 Ocak 2027 (Zimmet): <meta http-equiv="Content-Security-Policy"> Chrome'un önden
    tarayıcısını kapatır; ardından gelen her engelleyen betik bir öncekinin çalışması bitince istenir, yavaş 4G'de her biri
    ~580 ms. Zimmet'te beş betik LCP'yi 5,1 sn'ye çıkarmıştı; tahmini Lighthouse ölçümü (paralel sayar) 2,9 sn gösteriyordu."""
    out = []
    for h, s in metin.items():
        if not h.endswith('.html') or re.search(r'(^|/)(tests?|testler|node_modules)/', h):
            continue
        bas = s.split('</head>', 1)[0]
        i = re.search(r'<meta\b[^>]*http-equiv=["\']?Content-Security-Policy', bas, re.I)
        if not i:
            continue
        engel = [re.search(r'\bsrc=["\']([^"\']+)', a).group(1) for a in re.findall(r'<script\b[^>]*>', bas[i.start():], re.I)
                 if re.search(r'\bsrc=', a) and not re.search(r'\b(defer|async)\b|type=["\']?module', a, re.I)]
        if len(engel) >= 2:
            out.append((h, engel))
    return out


def yuklenmeyen_yazi_tipleri(metin, ek=None):
    """CSS/HTML'de adıyla çağrılıp hiçbir @font-face kuralında ya da Google Fonts bağlantısında geçmeyen yazı tipleri: [(dosya, ad)].
    ek: taranmayan klasörlerdeki (vendor/, lib/) CSS; yazı tipi tanımı çoğu zaman oradadır, yalnız tanım için okunur."""
    tanimli = set()
    for s in list(metin.values()) + list((ek or {}).values()):
        for blok in re.findall(r'@font-face\s*\{([^}]*)\}', s):
            for m in re.finditer(r"font-family\s*:\s*['\"]?([^;'\"}]+)", blok):
                tanimli.add(m.group(1).strip().lower())
        for m in re.finditer(r'fonts\.googleapis\.com/css2?\?([^"\'\s>]+)', s):
            for aile in re.findall(r'family=([^&:;]+)', m.group(1)):
                tanimli.add(urllib.parse.unquote_plus(aile).strip().lower())
    sonuc, gorulen = [], set()
    for f, s in metin.items():
        if not f.endswith(('.css', '.html', '.astro', '.svelte', '.vue')) or re.search(r'(^|/)(tests?|testler|docs|sablonlar|node_modules|dist)/', f):
            continue
        for m in re.finditer(r'(?<![-\w])font(?:-family)?\s*:([^;{}]*)', s):
            for ad in re.findall(r"['\"]([A-Za-z][\w -]{1,40})['\"]", m.group(1)):
                k = ad.strip().lower()
                if k in tanimli or k in SISTEM_YAZI or k in gorulen:
                    continue
                gorulen.add(k)
                sonuc.append((f, ad.strip()))
    return sonuc


# 1 Ocak 2027 (hata defteri: "Uzun metin sunucuyu bekletti"): kullanıcı metnine, uzunluğuna bakılmadan geri izleyebilen ifade uygulanıyordu.
# Bir metnin kullanıcıdan gelip gelmediği ve sınırının başka dosyada olup olmadığı koddan kesin bilinemez; her geri izleyebilen
# ifadeyi yazan kural yanlış alarma boğulur. Bu yüzden yalnız portföyde gerçekten çıkan iki kalıp aranır:
# e-posta biçimi (@'ten sonraki iki parça noktayı paylaşır) ve katalogdaki yer tutuculardan kurulan "her şeyi alan" ifade.
_GI_DISARI = re.compile(r'(^|/)(tests?|testler|tools?|araclar|scripts?|docs|sablonlar|node_modules|vendor|dist)/|\.test\.|(^|/)test_[^/]*\.py$|_test\.py$|\.min\.js$')
_GI_SINIF = r'(?:\[\^[^\]\n]*\]|\\S)'
_GI_EPOSTA = re.compile(_GI_SINIF + r'[+*]@((?:\[\^[^\]\n]*\]|\\S))[+*]\\\.' + _GI_SINIF + r'[+*]')
_GI_YER_TUTUCU = re.compile(r'[\'"`]\((?:\[\\\\s\\\\S\]|\.)[+*]\??\)[\'"`]')
_GI_KIRP = r'(?:\.(?:slice|substring)\(\s*0\s*,|\[:\s*\d+\]|\b\w+\([^()\n]*,\s*\d{2,4}\))'


def _gi_sinirli(satirlar, no, on, sonra):
    """Denetlenen değerin sınırı ifadeden önce (aynı satırın başında ya da üstteki 8 satırda) görünüyor mu?"""
    ust = '\n'.join(satirlar[max(0, no - 8):no]) + '\n' + on
    m = re.match(r'[^(\n]*\(\s*\(?\s*(?:String\(|str\()?([\w.?]+)', sonra)
    ad = m and m.group(1).replace('?', '').split('.')[-1]
    if not ad:   # zincirde ya da adı okunamayan değer: herhangi bir kırpma yeter
        return bool(re.search(_GI_KIRP, ust))
    ad = re.escape(ad)
    return bool(re.search(rf'\b{ad}\)?\??\.length\s*[<>]|\blen\([\w.]*\b{ad}\)\s*[<>]|\b{ad}\s*=[^=\n].*{_GI_KIRP}', ust))


def geri_izleyen_ifadeler(metin):
    """[(dosya, açıklama)]: uzunluk sınırı ifadeden önce görünmeyen e-posta denetimi ve yer tutuculardan kurulan ifade."""
    out = []
    for f, s in metin.items():
        if _GI_DISARI.search(f) or not re.search(r'\.(m?[jt]sx?|cjs|py)$', f) or ('@' not in s and 'RegExp(' not in s and 're.compile(' not in s):
            continue
        satirlar = s.splitlines()
        for no, satir in enumerate(satirlar):
            m = _GI_EPOSTA.search(satir) if '@' in satir else None
            if not m or satir.strip().startswith(('//', '*', '#')) or (m.group(1) != '\\S' and '.' in m.group(1)):
                continue   # noktayı dışarıda bırakan parça geri izlemez
            ad = re.match(r'\s*(?:export\s+)?(?:(?:const|let|var)\s+)?(\w+)\s*=\s*(?:/|re\.compile)', satir)
            if ad:   # adı verilmiş ifade: kullanıldığı her yere bakılır
                kul = re.compile(r'\b' + re.escape(ad.group(1)) + r'\.(?:test|exec|match|fullmatch|search)(?=\()')
                yerler = [(i, x[:k.start()], x[k.end():]) for i, x in enumerate(satirlar) for k in kul.finditer(x)]
            else:
                yerler = [(no, satir[:m.start()], satir[m.end():])]
            if any(not _gi_sinirli(satirlar, *y) for y in yerler):
                out.append((f, 'E-posta biçimi uzunluğa bakılmadan denetleniyor: önce uzunluk sınırı (254), sonra ifade'))
                break
        if _GI_YER_TUTUCU.search(s) and re.search(r'new RegExp\(|re\.compile\(', s) and re.search(r'\\\{\(?\\d', s) \
                and not re.search(r'(?:\.length|\blen\(\w+\))\s*>=?\s*(?:\d{3,}|_?[A-Z][A-Z_]{2,})', s):
            out.append((f, 'Yer tutuculardan kurulan ifade uzunluğa bakılmadan uygulanıyor: uzunluk sınırı koy, sabit sözleri metin aramasıyla bul'))
    return out


def tara(d, audit=False):
    depo = os.path.basename(os.path.abspath(d))
    F = dosyalar(d)
    B = []

    def b(sev, kural, mesaj, yer=''):
        if not istisna_mi(depo, kural, yer):
            B.append((sev, kural, mesaj, yer))

    # --- Depo hijyeni
    if not any(os.path.exists(os.path.join(d, x)) for x in ('LICENSE.md', 'LICENSE')):
        b('orta', 'lisans', 'Lisans dosyası yok (PolyForm Shield 1.0.0 ya da açık kaynak araçlarda Apache-2.0 beklenir)')
    elif os.path.exists(os.path.join(d, 'LICENSE')) and 'Apache License' in open(os.path.join(d, 'LICENSE'), encoding='utf-8', errors='ignore').read(800) \
            and not os.path.exists(os.path.join(d, 'NOTICE')):
        b('orta', 'lisans', 'Apache-2.0 lisanslı depoda NOTICE dosyası yok (ad ve telif kopyalarda bununla taşınır)')
    if not os.path.exists(os.path.join(d, '.github/dependabot.yml')):
        b('düşük', 'dependabot', 'Bağımlılık botu (dependabot.yml) yok')
    if any(f.endswith(('package.json', 'requirements.txt', 'pyproject.toml')) for f in F) and '.env' not in oku(os.path.join(d, '.gitignore')):
        b('orta', 'gitignore-env', '.gitignore .env içermiyor')
    for f in F:
        if f.startswith(ATLA) or f.endswith(IKILI):
            continue
        if re.search(r'(^|/)\.env$', f):
            b('YÜKSEK', 'env-depoda', '.env dosyası depoda', f)
        m = SECRET.search(oku(os.path.join(d, f)))
        if m:
            b('YÜKSEK', 'gizli-anahtar', f'Olası gizli anahtar ({m.group(0)[:10]}…)', f)

    # --- Aralık 2026 kararlarından gelen kurallar (docs/KONTROL_LISTESI.md)
    if not any(os.path.exists(os.path.join(d, x)) for x in ('SECURITY.md', '.github/SECURITY.md')):
        b('düşük', 'security-md', 'SECURITY.md yok: güvenlik açığının nasıl bildirileceği yazılmamış (şablon: sablonlar/guvenlik/SECURITY.md)')
    metin = {f: oku(os.path.join(d, f)) for f in F if not f.startswith(ATLA) and not f.endswith(IKILI)}
    for h, y, ad in eksik_ortak_betikler(metin):
        b('orta', 'ortak-betik-eksik', f'Sayfa {ad} parçasını yüklemiyor ama {y} kullanıyor: sayfa açılmaz; <script> satırını ekle', h)
    # lib/ çoğu projede kendi kodumuz (Destek Merkezi): genel ATLA listesi bu kuralda uygulanmaz
    for f, neden in geri_izleyen_ifadeler({f: metin.get(f) or oku(os.path.join(d, f)) for f in F if f.endswith(('.js', '.mjs', '.cjs', '.jsx', '.ts', '.tsx', '.py'))}):
        b('orta', 'sinirsiz-ifade', neden, f)
    for h, engel in sirali_engelleyen_betikler(metin):
        b('orta', 'sirali-engelleyen-betik', f'<head>de CSP meta satırından sonra {len(engel)} engelleyen betik ({", ".join(engel[:6])}) sırayla iner, '
          'yavaş ağda her biri ~0,6 sn: defer yaz; ilk boyamadan önce çalışması gerekeni tek betikte topla, gerekçeyle istisna yaz', h)
    for f, s in metin.items():
        if f.startswith('.github/workflows/') or f in ('.nvmrc', '.node-version'):
            for m in re.finditer(r"node-version:\s*['\"]?(\d+)" if f.startswith('.github') else r'^v?(\d+)', s, re.M):
                if m.group(1) != '26':
                    b('düşük', 'node-surumu', f'Node {m.group(1)}: portföy tek sürüm (26) kullanır', f)
    css = {f: s for f, s in metin.items() if f.endswith(('.css', '.html', '.astro', '.svelte', '.vue'))}
    # Soru bankası varsa kör çözücü denetimi de olmalı (23 Aralık 2026: şıklar bilmeden çözülüyordu, kullanıcı fark etti)
    soru = 0
    for f, s in metin.items():
        if f.endswith(('.js', '.json', '.mjs', '.ts', '.tsx', '.html')) and not re.search(r'(^|/)(tests?|testler|docs/ogrenme|sablonlar)/|package', f):
            soru += min(len(SORU_SIK.findall(s)), len(SORU_DOGRU.findall(s)))
    if soru >= 40 and not any(f.endswith('kor-cozucu.cjs') for f in F):
        b('orta', 'soru-denetimi', f'Çoktan seçmeli soru bankası var (en az {soru} soru) ama kör çözücü denetimi yok (şablon: sablonlar/soru-denetimi, kurallar: docs/SORU_YAZMA_KURALLARI.md)')
    hareketli = [f for f, s in css.items() if re.search(r'@keyframes|animation\s*:|scroll-behavior\s*:\s*smooth', s)]
    if hareketli and not any('prefers-reduced-motion' in s for s in metin.values()):
        b('düşük', 'azaltilmis-hareket', 'Animasyon var ama prefers-reduced-motion yok (hareket hassasiyeti olan kullanıcı)', hareketli[0])
    # Adı yazılan yazı tipi siteyle gelmeli (28 Aralık 2026, Kıvılcım: 'DM Sans' yalnız adla çağrılıyordu, @font-face yoktu;
    # yalnız cihazında yüklü olan görüyordu, öteki herkes yedek yazıyı; geniş yedek yazıda satırlar taşıp ana ekran kayıyordu).
    # Sistem yazı tipleri ve Google Fonts bağlantısıyla gelenler sayılmaz. Bilerek ezilen ad istisnalar.json'da "yer": "<ad>".
    yazi_ek = {f: oku(os.path.join(d, f)) for f in F if f.endswith('.css') and f.startswith(ATLA)}
    for f, ad in yuklenmeyen_yazi_tipleri(metin, yazi_ek):
        b('düşük', 'yazi-tipi-yuklenmiyor', f"'{ad}' yazı tipi adıyla çağrılıyor ama @font-face ile gelmiyor: yalnız cihazında yüklü olan görür; dosyayı siteye ekle ya da adı kaldır", f'{f} ({ad})')
    gizleme = [f for f, s in metin.items() if f.endswith(('.html', '.js', '.jsx', '.ts', '.tsx', '.astro', '.svelte', '.vue'))
               and re.search(r'<[a-zA-Z][^<>]*\shidden(\s|>|=\{)|\.hidden\s*=|(set|toggle)Attribute\(\s*[\'"]hidden', s)]
    if gizleme and any(re.search(r'\bdisplay\s*:\s*(flex|grid|block|inline-flex)', s) for s in css.values()) and \
            not any(re.search(r'\[hidden\][^{]*\{[^}]*display\s*:\s*none', s) for s in metin.values()):
        b('düşük', 'hidden-ezme', 'hidden özniteliği kullanılıyor ama [hidden]{display:none!important} kuralı yok: display veren sınıf öğeyi gösterebilir', gizleme[0])
    sunucu = any(re.search(r'(^|/)(Dockerfile|compose\.ya?ml|docker-compose\.ya?ml)$', f) for f in F)
    tz_var = any(re.search(r'tzset\(|ZoneInfo|timezone\.utc|\bTZ\s*[=:]', s) for s in metin.values())
    if sunucu and not tz_var:
        for f, s in metin.items():
            if f.endswith('.py') and not re.search(r'(^|/)(tests?|testler)/|(^|/)test_[^/]*$|_test\.py$', f) and \
                    re.search(r'datetime\.(now|today)\(\s*\)|date\.today\(\s*\)', s):
                b('düşük', 'saat-dilimi', 'Sunucuda saat dilimi belirtilmeden şimdiki zaman: konteyner UTC ise gün sınırı 3 saat kayar', f)
    olculen = [f for f, s in metin.items() if 'olcum.ysfdurak' in yorum_satirsiz(s, f) and not f.endswith('.md') and not re.search(r'(^|/)(\.env|.*ornek.*\.json)|(^|/)(tests?|testler|tools|araclar)/', f)]   # test izin listesindeki ya da derleme denetimindeki adres ölçüm sayılmaz (WDL tools/build.js, 29 Aralık 2026)
    if olculen and not any(re.search(r'ysfdurak\.com/(tr/gizlilik|en/privacy|gizlilik)|href=\{?[^>]{0,120}(gizlilik|privacy)', s, re.I) for f, s in metin.items() if not f.endswith('.md')):
        b('düşük', 'gizlilik-baglantisi', 'Ölçüm betiği var ama arayüzde gizlilik bağlantısı yok (ysfdurak.com/tr/gizlilik/)', olculen[0])

    # Demoda gerçek görüntü (18 Kasım 2026 kararı; hata defteri "Gerçek video kararı Duruş'ta uygulandı, Zaman Etüdü'nde
    # demo sentetik kaldı", 20 Aralık 2026): kullanıcıya açılan demo medyası sentetik/çöp adam olmamalı. Test fikstürü
    # olarak kalan sentetik dosya, uygulama kodunda anılıyorsa istisnalar.json'da gerekçesiyle yazılır. "Sentetik Veri
    # Atölyesi" bir proje adıdır, medya türü değil (sentetik-veri-*).
    _demo_disari = re.compile(r'(^|/)(tests?|test|tools?|Tools|araclar|docs|Checks|sablonlar|node_modules|dist)/|\.test\.|(^|/)test_[^/]*\.py$|\.md$')
    _sentetik_medya = re.compile(r'[\w\-/.]{0,120}(sentetik(?!-veri)|synthetic(?!-data)|stick-?figure|cop-?adam|copadam)[\w\-]{0,80}\.(mp4|webm|mov|jpe?g|png|gif|webp)\b', re.I)
    for f, s in metin.items():
        # Ucuz ön süzgeç: yorum ayıklama büyük dosyalarda yavaş (ilk sürüm haftalık taramayı dakikalarca uzattı).
        if f.endswith(('.html', '.js', '.mjs', '.jsx', '.ts', '.tsx', '.astro', '.cs', '.py')) and not _demo_disari.search(f) \
                and _sentetik_medya.search(s):
            m = _sentetik_medya.search(yorum_satirsiz(s, f))
            if m:
                b('orta', 'sentetik-demo', f'Uygulamanın açtığı demo medyası sentetik görünüyor ({m.group(0)[-60:]}): demoda gerçek görüntü kullanılır', f)

    # Geri bildirim yolu (Aralık 2026 kararı): arayüzü olan her projede kullanıcı görüşünü iletebilmeli. Ölçülen projede
    # ortak düğme (olcum.ysfdurak.com), sözlü projede ağ isteği göndermeyen şablon (sablonlar/geri-bildirim), masaüstünde
    # Yardım menüsü; e-posta ya da GitHub konu bağlantısı da sayılır.
    arayuz = [f for f in F if not f.startswith(ATLA) and not re.search(r'(^|/)(docs|tests?|test|ornek|examples?|sablonlar)/', f)
              and (re.search(r'(^|/)index\.html$|\.xaml$|(^|/)app/page\.tsx$', f) or 'QMainWindow' in metin.get(f, ''))]
    yol_desen = re.compile(r'olcum\.ysfdurak|geri-bildirim\.js|geriBildirim|issues/new|mailto:|feedbackFormUrl|data-act="feedback"|geri_bildirim')
    _disari = re.compile(r'(^|/)(node_modules|vendor|lib|dist|tests?|tools?|araclar)/|\.test\.|(^|/)test_[^/]*\.py$|\.md$')   # kütüphane, test, araç, belge sayılmaz
    if arayuz and not any(yol_desen.search(t) for f, t in metin.items() if not _disari.search(f)):
        b('düşük', 'geri-bildirim-yolu', 'Arayüz var ama geri bildirim yolu yok: sablonlar/geri-bildirim (ağ isteği göndermez) ya da ortak ölçüm düğmesi', arayuz[0])

    # Kurum kurulumunda da geri bildirim yolu (15 Aralık 2026): ortak ölçüm düğmesi yalnız resmî demoda yüklenir. Kurum kiti
    # olan projede ölçüm yükleyicisi varsa resmî demo dışı için ağ isteği göndermeyen şablonun kopyası da olmalı. Altı
    # projede (İvme, Kalkan, Kıvılcım, Nabız, Termin, Zimmet) kurumda "Geri bildirim ver" hiç yoktu; geri-bildirim-yolu
    # kuralı ölçüm betiğini yol saydığı için yakalamamıştı. Kendi kurum içi yolu olan proje istisnalar.json'a gerekçe yazar.
    kurum_kiti = any(re.search(r'(^|/)kurulum/|(^|/)KURULUM\.md$', f) for f in F)
    olcum_yukleyen = [f for f, s in metin.items() if not _disari.search(f) and re.search(r'olcum\.ysfdurak\.com/olcum\.js|"/olcum\.js"', s)]
    # Kesit SQL, Python, Power BI: düğme kurumda da var, adresi config.js'teki feedbackFormUrl'dir (29 Aralık 2026: yanlış alarmdı)
    kendi_yolu = any('feedbackFormUrl' in s for f, s in metin.items() if not _disari.search(f))
    if arayuz and kurum_kiti and olcum_yukleyen and not kendi_yolu and not any(re.search(r'(^|/)geri-bildirim\.js$', f) and not _disari.search(f) for f in F):
        b('düşük', 'kurum-geri-bildirim', 'Ortak ölçüm düğmesi yalnız resmî demoda; kurum kurulumunda "Geri bildirim ver" yolu yok: sablonlar/geri-bildirim kopyasını resmî demo dışında yükle', olcum_yukleyen[0])

    # Yüklenen CSV'nin kodlaması (18 Aralık 2026, İvme kör test ön kontrolü; ilk kez Termin/Sırdaş): Türkçe Excel'in CSV
    # kaydı Windows-1254'tür; File.text() UTF-8 varsayar ve "Ayşe"yi "Ay\ufffde" yapar. CSV okuyan web kodunda dosya
    # nesnesinin .text()'i çağrılıyor ve dosyada 1254/TextDecoder yoksa bulgu.
    for f, _t in metin.items():
        if _disari.search(f) or not re.search(r'\.(t|j)sx?$|\.mjs$', f) or re.search(r'(^|/)tests?/|\.test\.', f):
            continue
        # JSON.parse(await f.text()) uygulamanın kendi JSON dosyasıdır, CSV değil (19 Aralık 2026, Teşvik'te yanlış alarm)
        _okuma = [m for m in re.finditer(r'\b(f|file|dosya|blob|fl)\.text\(\)', _t) if not re.search(r'(JSON\.parse|\biceAl|yedektenOku)\(\s*(await\s+)?$', _t[max(0, m.start() - 40):m.start()])
                  and not re.search(r'^.{0,60}JSON\.parse\(', _t[m.end():m.end() + 90], re.S)]
        if re.search(r'csv', _t, re.I) and _okuma and not re.search(r'1254|TextDecoder', _t):
            b('orta', 'csv-kodlama', "Yüklenen CSV File.text() ile okunuyor: Türkçe Excel CSV'si (Windows-1254) bozulur; önce katı UTF-8, olmazsa windows-1254 dene", f)
    artik = [f for f in F if re.search(r'(^|/)__pycache__/|\.pyc$|(^|/)\.DS_Store$|(^|/)Thumbs\.db$', f)]
    if artik:
        b('düşük', 'derleme-artigi', f'Derleme/işletim sistemi artığı depoda ({len(artik)} dosya): .gitignore\'a ekle, git rm --cached', artik[0])
    # İngilizce sürüm: DOM çevirmeni (araclar/ceviri) yerine anahtar tabanlı i18n (araclar/i18n); i18n varsa denetimi CI'da
    if 'ceviri.json' in F or any(re.search(r'(^|/)ceviri\.js$', f) and not f.startswith('araclar/') and 'MutationObserver' in metin.get(f, '') for f in F):
        b('orta', 'eski-cevirmen', 'DOM çevirmeni (ceviri.js) kullanılıyor: anahtar tabanlı çeviriye taşı (araclar/i18n/README.md)',
          'ceviri.json' if 'ceviri.json' in F else next(f for f in F if f.endswith('ceviri.js')))
    if 'i18n.json' in F and not any(f.startswith('.github/workflows/') and 'i18n_kontrol.py' in metin.get(f, '') for f in F):
        b('orta', 'i18n-denetimi', "i18n.json var ama CI'da tools/i18n/i18n_kontrol.py çalışmıyor", 'i18n.json')
    # Ortak adlar (araclar/portfoy/sozluk.json): kanonu verilmiş kavramda kanon dışı ad bulgu olur; ders içerikleri sayılmaz
    try:
        _soz = json.load(open(os.path.join(KOK, 'araclar/portfoy/sozluk.json'), encoding='utf-8'))['kavramlar']
    except (OSError, ValueError):
        _soz = []
    _icerik = re.compile(r'(^|/)(ders|govde|desktop|en)/|(^|/)c\d+\.js$|interview\.js$|kesit\.js$|i18n.*en|/en\.json$')
    for k in _soz:
        kanon = k['kanon'] if isinstance(k['kanon'], list) else [k['kanon']] if k['kanon'] else []
        if not kanon:
            continue
        for ad in k['adlar']:
            if ad in kanon:
                continue
            desen = re.compile(r"[>'\"`]\s*" + re.escape(ad).replace("\\'", "\\\\?'") + r"\s*[<'\"`]")
            for f, s in metin.items():
                if f.endswith(('.html', '.js', '.jsx', '.ts', '.tsx', '.astro', '.mjs')) and not _icerik.search(f) and desen.search(s):
                    b('düşük', 'ortak-ad', f'"{ad}" yerine ortak ad: {" / ".join(kanon)} ({k["kavram"]})', f)
                    break
    # Dışa aktarma dürüstlüğü: düz .csv veren bağlantıda "Excel'e aktar" yazıyorsa "(CSV)" eki gerekir
    for f, s in metin.items():
        if f.endswith(('.html', '.js', '.jsx', '.ts', '.tsx')) and not _icerik.search(f):
            # Dosya .csv üretiyor/bağlıyor, hiç .xlsx üretmiyor ve düğme ekisiz "Excel'e aktar" diyorsa
            if re.search(r"\.csv\b|text/csv", s) and not re.search(r"\.xlsx\b|spreadsheetml", s) and \
                    re.search(r"Excel\\?'e aktar(?![a-zçğıöşü])(?!\s*\(CSV)", s):
                b('düşük', 'disa-aktarma-adi', "CSV veren düğme 'Excel'e aktar' diyor: 'Excel'e aktar (CSV)' ya da 'CSV indir'", f)

    # --- GitHub Actions
    for wf in [f for f in F if f.startswith('.github/workflows/')]:
        t = oku(os.path.join(d, wf))
        if not re.search(r'^permissions:', t, re.M):
            b('orta', 'actions-yetki', 'Üst düzey permissions yok (varsayılan yazma yetkisi)', wf)
        if 'pull_request_target' in t:
            b('YÜKSEK', 'actions-prt', 'pull_request_target kullanılıyor', wf)
        for u in re.findall(r'uses:\s*(\S+)', t):
            if '@' not in u and not u.startswith('./'):
                b('orta', 'actions-surum', f'Sürümsüz action: {u}', wf)
        if re.search(r'run:.*\$\{\{\s*github\.event\.(issue|pull_request|comment|review)[a-z_.]*\.(title|body|head_ref)', t):
            b('YÜKSEK', 'actions-enjeksiyon', 'Kullanıcı metni doğrudan run: içinde', wf)
        # Hata defteri: "Test 20 dakika sürdü, 17'si yazı tipi indirmekti": GitHub makinesinde Chromium'un kitaplıkları kuruludur;
        # --with-deps her koşuda Ubuntu yansısından 22 MB Uzak Doğu yazı tipi indirir ve yansı yavaşlayınca işi süre sınırına götürür.
        if re.search(r'playwright install[^\n]*--with-deps(?![^\n]*(webkit|firefox))', t):
            b('orta', 'actions-yazi-tipi', "playwright install --with-deps: her koşuda apt'tan yazı tipi iner (yansı yavaşlayınca 16 dk); 'playwright install chromium' yeter", wf)
        # Hata defteri: "Uzun süren iş rapora yazılıyor, kesilmiyordu": sınırsız iş takılınca 6 saat döner ve sırayı doldurur
        for ad, ne in sinirsiz_isler(t):
            b('orta', 'actions-sure-siniri', f"'{ad}' işinin süre sınırı: {ne}; timeout-minutes en çok 20 olur, fazlası aynı satırda '# neden: ...' ister", wf)
        # Hata defteri: "Ölçüm sağlığı denetimi kendi boş çalıştırmalarıyla iptal edildi" — check_run/workflow_run her olayda
        # çalıştırma açar; iş akışı düzeyindeki concurrency grubu, işi `if` ile atlanacak bu çalıştırmaların bekleyen gerçek işi
        # iptal etmesine yol açar. Eşzamanlılık iş düzeyinde olmalı (`if` önce değerlendirilir).
        if re.search(r'^\s{2}(check_run|check_suite|workflow_run|status):', t, re.M) and re.search(r'^concurrency:', t, re.M):
            b('orta', 'actions-olay-esz', 'check_run/workflow_run ile iş akışı düzeyinde concurrency: atlanan çalıştırmalar gerçek işi iptal eder; concurrency işe taşınmalı', wf)
        # Hata defteri: "Her PR'ın testi iki kez koşuyordu" — dalsız push + pull_request aynı commit'i iki kez sınar
        if cift_kosu(t):
            b('orta', 'actions-cift-kosu', "push dalsız ve pull_request var: her PR'ın testi iki kez koşar; push'a branches: [main] yaz (sürümü etiketle yayımlıyorsa tags: ['v*'] da)", wf)
        # Hata defteri: "Sürüm açıldı ama paketi üretilmedi" — çift koşu düzeltilirken etiket tetiği de gitmişti
        if olu_etiket_adimi(t):
            b('YÜKSEK', 'actions-olu-etiket', "refs/tags koşullu adım var ama push etiketleri dinlemiyor: sürüm paketsiz çıkar; push'a tags: ['v*'] yaz", wf)
        # Hata defteri: "Yeni değişiklikte eski PR koşusu durmuyordu" — kısa (5 dk altı sınırlı) işler sayılmaz
        if eski_kosu_surer(t):
            b('orta', 'actions-eski-kosu', "pull_request var, concurrency yok: PR'a yeni değişiklik gelince eski koşu boşuna sürer", wf)
        # Hata defteri: "cron saat dilimi karışıklığı" — Actions cron'u UTC'dir; satırda yerel saat notu olsun
        for c in re.findall(r'^\s*-\s*cron:\s*([\'"][^\'"]+[\'"])\s*$', t, re.M):
            if c.strip('\'"') != '*/10 * * * *':
                b('düşük', 'cron-saat', f'cron {c} için yerel saat notu yok (ör. # 07:37 TR); Actions cron UTC çalışır', wf)

    for mesaj, yer in sessiz_yesil(F, lambda f: oku(os.path.join(d, f))):
        b('orta', 'sessiz-yesil', mesaj, yer)

    # --- Windows betikleri (hata defteri: ".cmd dosyasında Türkçe harfli yol", "PowerShell 5.1 Brotli'li sayfayı okuyamadı")
    for f in F:
        if f.startswith(ATLA):
            continue
        if f.lower().endswith(('.cmd', '.bat')):
            for n, s in enumerate(oku(os.path.join(d, f)).splitlines(), 1):
                yorum = re.match(r'\s*(@?rem\b|::)', s, re.I)
                if not yorum and re.search(r'[^\x00-\x7F]', s):
                    b('orta', 'cmd-turkce', 'cmd betiğinde ASCII dışı harf (kod sayfası 857 bozar); yol için %~dp0, Türkçe metin için .ps1', f'{f}:{n}')
                    break
        if f.lower().endswith('.ps1'):
            for n, s in enumerate(oku(os.path.join(d, f)).splitlines(), 1):
                if re.search(r'Accept-Encoding', s, re.I) and re.search(r'\bbr\b', s):
                    b('orta', 'ps-brotli', 'PowerShell isteği Brotli (br) kabul ediyor; Windows PowerShell 5.1 içeriği açamaz', f'{f}:{n}')

    # --- Eski karar ifadeleri (hata defteri: "Yeni ürün kararı bütün belgelere yayılmadı")
    for f, n, yeni, satir in eski_karar.denetle(d, depo):
        b('orta', 'eski-karar', f'Değişmiş kararın eski ifadesi (yenisi: {yeni}): {satir[:80]}', f'{f}:{n}')

    # --- Web sayfaları: CSP ve dış kaynak
    hdr = ''.join(oku(os.path.join(d, f)) for f in F if f.endswith('_headers'))
    for h in [f for f in F if f.endswith('.html') and not f.startswith(ATLA + ('tools/', 'araclar/', 'tests/', 'test/', 'docs/arsiv'))]:
        t = oku(os.path.join(d, h))
        if len(t) < 200 or re.search(r'http-equiv="refresh"', t, re.I):
            continue
        if 'Content-Security-Policy' not in t and "default-src" not in hdr:
            b('orta', 'csp', 'Sayfada içerik güvenlik politikası (CSP) yok', h)
        for m in re.finditer(r'<script[^>]+src=["\'](?:https?:)?//([^"\'/]+)', t):
            b('orta', 'dis-betik', f'Dış adresten betik: {m.group(1)}', h)
        if re.search(r'<a [^>]*target=["\']_blank["\'](?![^>]*noopener)(?![^>]*noreferrer)[^>]*>', t):
            b('düşük', 'noopener', 'target=_blank bağlantıda rel=noopener yok', h)
        # Aralık 2026 portföy taraması: satır içi betiğe izin veren CSP, kaydedilmiş XSS'i (içe aktarılan yedek) durduramaz.
        # Kesit Excel 'self' ile çalışıyor; yeni ve güncellenen sayfa aynı düzeye çekilir.
        csp = re.search(r'Content-Security-Policy"\s+content="([^"]+)"', t)
        if csp and re.search(r"script-src[^;]*'unsafe-inline'", csp.group(1)):
            b('düşük', 'csp-satir-ici', "CSP satır içi betiğe izin veriyor (script-src 'unsafe-inline'); betikleri dosyaya taşı", h)
    for m in re.finditer(r"Content-Security-Policy:[^\n]*script-src[^;\n]*'unsafe-inline'", hdr):
        b('düşük', 'csp-satir-ici', "CSP satır içi betiğe izin veriyor (script-src 'unsafe-inline'); betikleri dosyaya taşı", '_headers')

    # --- Önbellek (hata defteri "Yayından sonra yeni sayfa eski kodla açıldı", Kıyas 0.6.0, 23 Aralık 2026): sayfa her
    # açılışta yenilenirken adı değişmeyen kod dosyası süreyle tutulursa ikisi birkaç dakika uyuşmaz. Adında özet taşıyan dosya
    # (immutable) serbesttir; ötekiler no-cache ile her açılışta sorulur.
    for h in [f for f in F if f.endswith('_headers') and not f.startswith(ATLA)]:
        yol = ''
        for n, s in enumerate(oku(os.path.join(d, h)).splitlines(), 1):
            if s[:1] in ('/', 'h'):
                yol = s.strip()
            m = re.match(r'\s+Cache-Control:.*max-age=(\d+)', s, re.I)
            if m and int(m.group(1)) and 'immutable' not in s.lower() and re.search(r'^(/\*|/(js|css|src|assets)/.*|.*\.(m?js|css))$', yol):
                b('orta', 'kod-onbellegi', f'{yol} {m.group(1)} saniye önbellekte: yayından sonra yeni sayfa eski kodla açılır; Cache-Control: no-cache yaz', f'{h}:{n}')

    # --- Ortak arayüz sözlüğü (docs/ORTAK_ARAYUZ.md): aynı şey her projede aynı adla görünür
    for h in [f for f in F if f.endswith(('.html', '.js', '.mjs', '.jsx', '.ts', '.tsx')) and not f.startswith(ATLA + ('tools/', 'araclar/', 'tests/', 'test/', 'docs/'))
              and not f.endswith('.min.js')]:
        t = oku(os.path.join(d, h))
        for yanlis, dogru in SOZLUK:
            if re.search(yanlis, t):
                b('düşük', 'ortak-sozluk', f'Ortak sözlük dışı arayüz terimi; "{dogru}" kullan', h)
                break

    # --- Yerel MCP sunucusu klasör verilmeden ev klasörünün tamamını izinli saymasın (MCP turu, 19 Aralık 2026: beş
    # projede "klasör verilmezse ev klasörü" varsayılanı vardı). Klasör yoksa dosya erişimi kapalı olmalı.
    for f in F:
        if f.startswith(ATLA) or 'mcp' not in f.lower() or not f.endswith(('.js', '.mjs', '.ts')):
            continue
        if re.search(r'\?\s*\w+\s*:\s*\[\s*os\.homedir\(\)\s*\]', oku(os.path.join(d, f))):
            b('orta', 'mcp-ev-klasoru', 'MCP sunucusu klasör verilmezse ev klasörünün tamamını izinli sayıyor; klasör yoksa dosya erişimi kapalı olsun', f)

    # --- uvicorn bağlantı sınırı (Emanet, gece yük testi 19-22 Aralık 2026; hata defteri "Boştaki bağlantılar 200'lük
    # sınırı doldurdu"): limit_concurrency iş değil AÇIK BAĞLANTI sayar, boştaki keep-alive bağlantısı da sayılır. Düşük
    # sınır dolunca sağlık denetimi dahil her istek 503 alır. Yoğunluk iş kapısıyla sınırlanır (sablonlar/python-servis/
    # servis/kapi.py); bağlantı sınırı en az 1000 olur. Sabit sayı ya da ortam değişkeninin sabit varsayılanı denetlenir; işlevle hesaplanan değer geçer.
    for f in F:
        if f.startswith(ATLA) or not f.endswith('.py') or '/test' in '/' + f:
            continue
        for m in re.finditer(r'limit_concurrency\s*=\s*(?:int\(\s*os\.environ\.get\(\s*["\'][^"\']+["\']\s*,\s*["\'](\d+)["\']\s*\)\s*\)|(\d+))', oku(os.path.join(d, f))):
            deger = m.group(1) or m.group(2)
            if int(deger) < 1000:
                b('orta', 'baglanti-siniri', f'uvicorn limit_concurrency={deger} boştaki bağlantıları da sayar, dolunca her istek 503 alır; yoğunluğu iş kapısıyla sınırla (sablonlar/python-servis/servis/kapi.py), bağlantı sınırını en az 1000 yap', f)
                break

    # --- openpyxl grafiği: eksende "delete" yazılmazsa gerçek Excel ay adlarını ve tutarları göstermez, LibreOffice gösterir
    # (Bütçe Power Query şablonu, 23 Aralık 2026).
    cizen = [f for f in F if f.endswith('.py') and not f.startswith(ATLA + ('tests/', 'test/')) and '/tests/' not in f
             and re.search(r'^\s*(?:from openpyxl\.chart|import openpyxl\.chart)', oku(os.path.join(d, f)), re.M)]
    if cizen and not any(re.search(r'\.delete\s*=\s*False', oku(os.path.join(d, f))) for f in F if f.endswith('.py')):
        b('orta', 'grafik-ekseni', 'openpyxl grafiğinde eksen açıkça açılmamış: gerçek Excel eksen yazılarını göstermez; x_axis.delete = False ve y_axis.delete = False yaz', cizen[0])

    # --- Dosyaya yazılan formülde SUMPRODUCT(MAX(dizi)): gerçek Excel içteki MAX'ı dizi saymaz, sonuç sessizce yanlış çıkar;
    # LibreOffice doğru hesaplar (Bütçe Power Query şablonu, 23 Aralık 2026: 7 kalem yerine 0).
    for f in F:
        if f.endswith(('.py', '.js', '.mjs', '.cjs', '.ts', '.vba', '.bas')) and not f.startswith(ATLA + ('tests/', 'test/')) and '/test' not in '/' + f:
            if re.search(r'["\'`=\-+(]SUMPRODUCT\((?:MAX|MIN|IF)\(\(', oku(os.path.join(d, f))):
                b('orta', 'dizi-formulu', 'SUMPRODUCT(MAX(dizi)) gerçek Excel\'de dizi hesaplanmaz, sonuç yanlış çıkar: dizi formülü yaz (openpyxl ArrayFormula, VBA FormulaArray)', f)

    # --- MCP girdisi katı olsun: tanınmayan alan sessizce atılırsa araç başka bir işi yapıp başarılı görünür (24 Aralık 2026,
    # hata defteri "MCP aracı yanlış yazılan alanı sessizce yok sayıyordu"; 16 depo).
    for f in F:
        if f.startswith(ATLA + ('tests/', 'test/', 'sablonlar/')) or '/test' in '/' + f or not f.endswith(('.js', '.mjs', '.ts', '.py')):
            continue
        t = yorum_satirsiz(oku(os.path.join(d, f)), f)
        gevsek = ('registerTool(' in t and re.search(r'\bz\.object\(', t)) if not f.endswith('.py') else (
            re.search(r'\b(?:MCPServer|FastMCP)\(', t) and 'kati_girdi(' not in t)
        if gevsek:
            b('orta', 'mcp-kati-girdi', 'MCP aracı tanınmayan alanı sessizce atar: z.object yerine z.strictObject (alan adlarını söyleyen iletiyle), Python\'da kati_girdi() (sablonlar/python-servis)', f)

    # --- Ortak şablon kopyaları: "Kaynak: ysfdurak.com/sablonlar/…" satırı olan dosya kaynağıyla aynı kalmalı. lib/ burada
    # atlanmaz: ATLA'daki lib/ dışarıdan gelen kütüphane içindir, oysa Destek ve İvme kendi kodunu lib/'de tutar ve ortak
    # paketler (ör. sablonlar/ice-aktarma) oraya kopyalanabilir (21 Aralık 2026).
    # Yayma tek komut: python3 araclar/portfoy/kopya_yay.py <depo> --yaz. Bir haftadan uzun eski kalan kopya 'kopya-gecikti' olur ve
    # projenin sonraki PR'ını durdurur (pr_tara.py): CSV paketinin acil düzeltmesi 27 Aralık 2026'da şablonda çıktı, 8 projede kaldı.
    for f, ad, kaynak in kopyalar(d, F, depo):
        kopya = oku(os.path.join(d, f))
        if istisna_mi(depo, 'kopya-sapma', f) or kopya_ozu(oku(kaynak)) == kopya_ozu(kopya):   # bilerek ayrılan kopya gecikmiş de sayılmaz
            continue
        gun, test = kopya_gecikme(kaynak, kopya), re.search(r'(^|/)(tests?|testler)/', f)
        if gun is not None and gun > KOPYA_SURESI:
            b('orta' if test else 'YÜKSEK', 'kopya-gecikti', f'{"Test" if test else "Ürün kodundaki"} şablon kopyası {gun} gündür eski ({ad}): python3 araclar/portfoy/kopya_yay.py <depo> --yaz', f)
        else:
            b('orta', 'kopya-sapma', f'Şablon kopyası kaynağından ayrılmış ({ad}); değişikliği önce şablonda yap, sonra kopyala', f)

    # --- "Bugün" UTC'den alınmasın (ortak çatı paket 3, 22 Aralık 2026): Türkiye'de 00.00-03.00 arasında bir gün geride kalır.
    # Sunucu ve ortak kayıt trGunu(), verisi cihazda kalan araç yerelGun() kullanır (sablonlar/ortak-cati/zaman.mjs).
    BETIK = ('.js', '.mjs', '.jsx', '.ts', '.tsx', '.html')
    URUN_DISI = ('tests/', 'test/', 'tools/', 'araclar/', 'docs/', 'scripts/', 'demo/', 'uretec/', 'sunucu/')
    urun = [f for f in F if f.endswith(BETIK) and not f.startswith(ATLA + URUN_DISI) and not f.endswith(IKILI)
            and not re.search(r'(^|/)(tests?|node_modules|dist|vendor)/|\.test\.', f)]
    for f in urun:
        n = len(re.findall(r'new Date\(\)\s*\.toISOString\(\)\s*\.(?:slice|substring)\(\s*0\s*,\s*10\s*\)', yorum_satirsiz(oku(os.path.join(d, f)), f)))
        if n:
            b('düşük', 'utc-gun', f'"Bugün" UTC günüyle alınıyor ({n} yer); gece 00.00-03.00 arasında bir gün geride kalır: ortak-cati/zaman.mjs trGunu() ya da yerelGun()', f)

    # --- Sabit Türkiye saati (27 Aralık 2026): İngilizcesi olan ve kuruma sunulan çok kullanıcılı ürün başka ülkede kurulabilir.
    # Orada gün, gecikme ve rapor kurumun saatine göre kesilmeli: sablonlar/ortak-cati/saat-dilimi.mjs.
    if depo in SAAT_AYARLI:
        SABIT = r"timeZone\s*:\s*['\"]Europe/Istanbul|T\d\d:\d\d(?::\d\d(?:\.\d+)?)?\+03:00['\"`]|\+\s*3 ?\* ?(?:3_?600_?000|3600e3|36e5)|'\+3 hours'"
        SABIT_PY = r"timedelta\(hours=3\)|ZoneInfo\(['\"]Europe/Istanbul"
        for f in [f for f in F if f.endswith(BETIK + ('.py',)) and not f.startswith(tuple(a for a in ATLA if a != 'lib/') + URUN_DISI)   # kendi kodunu lib/'de tutanlar
                  and not re.search(r'(^|/)(tests?|node_modules|dist|vendor)/|\.test\.|\.min\.', f)]:
            if re.search(r'(^|/)(ortak-zaman|saat-dilimi)\.m?js$', f):
                continue
            n = len(re.findall(SABIT_PY if f.endswith('.py') else SABIT, yorum_satirsiz(oku(os.path.join(d, f)), f)))
            if n:
                b('orta', 'sabit-saat-dilimi', f'Türkiye saati kodda sabit ({n} yer); yurt dışındaki kurumda gün ve gecikme yanlış olur: ortak-cati/saat-dilimi.mjs', f)

    # --- Sayı alanı tekerlekte değişmesin (ortak çatı paket 2): hata defterinde yedi projede tekrarlandı; ekran testi olmayan
    # depoda kimse yakalamıyordu. Sayı alanı olan arayüzde sayiAlaniKoru() ya da eşdeğeri aranır.
    alanli = [f for f in urun if re.search(r'<input\b[^>]*\btype=["\']?number|type\s*:\s*["\']number["\']\s*,\s*(?:min|max|step|inputmode|name|class|value)', oku(os.path.join(d, f)))]
    if alanli and not any(re.search(r'sayiAlaniKoru\(\)|addEventListener\(\s*["\']wheel["\'][^\n]*(?:number|\btekerlek\b)', oku(os.path.join(d, f))) for f in urun):
        b('düşük', 'sayi-alani-tekerlek', f'Sayı alanı var ama tekerlek koruması yok ({len(alanli)} dosya): sayfa kaydırılınca değer değişir; ortak-cati/arayuz.mjs sayiAlaniKoru()', alanli[0])

    # --- Evren paketi (sablonlar/evren/evren.json): ortak demo evreninin kopyası kaynağıyla aynı kalmalı. JSON'da yorum
    # olmadığı için kaynak "_kaynak" anahtarında yazar. Projeye özgü ekler kopyaya değil projenin kendi dosyasına yazılır.
    for f in F:
        if f.startswith(ATLA) or not f.endswith('evren.json') or depo == 'ysfdurak.com':
            continue
        icerik = oku(os.path.join(d, f))
        if '"_kaynak": "ysfdurak.com/sablonlar/evren/evren.json"' not in icerik[:300]:
            continue
        kaynak = os.path.join(KOK, 'sablonlar/evren/evren.json')
        if os.path.isfile(kaynak) and oku(kaynak) != icerik:
            b('orta', 'kopya-sapma', 'Evren paketi kopyası kaynağından ayrılmış; değişikliği sablonlar/evren/uret.py\'de yap, esitle.sh ile kopyala', f)

    # --- Node sunucusu: "GET //" adresi new URL'de hata atar. Ne try içinde ne de .catch ile sarılıysa yakalanmayan hata
    # bütün süreci kapatır (ölçüm servisi, 17 Aralık 2026: kimliksiz tek istekle servis düşüyordu).
    for f in F:
        if f.startswith(ATLA) or not re.search(r'\.(m?js|ts)$', f) or re.search(r'(^|/)(tests?|tools|araclar|vendor|dist|sablonlar)/|\.(test|spec)\.', f):
            continue
        s = oku(os.path.join(d, f))
        if re.search(r'handle\(req, res\)\s*\.catch\(|\bisle\(req, res\)\s*\.catch\(', s):
            continue
        L = s.splitlines()
        for i, satir in enumerate(L):
            # Yalnız göreli adres (ikinci değişken var): Worker ve service worker'da req.url zaten tam adrestir.
            if not re.search(r'=\s*new URL\(req\.url\s*,', satir):
                continue
            # En yakın işlev başına kadar geri git; eşzamansız değilse çağıranın try'ı yakalar.
            bas = next((j for j in range(i, -1, -1) if re.search(r'\bfunction\b|=>\s*\{\s*$', L[j])), 0)
            if 'async' in L[bas] and not re.search(r'\btry\b', '\n'.join(L[bas:i + 1])):
                b('YÜKSEK', 'url-try', 'İstek adresi try dışında çözülüyor: "GET //" yakalanmayan hatayla süreci kapatır', f'{f}:{i + 1}')

    # --- İngilizce sürümde gün/ay sırası: "02.03.2026" ABD'li okura 3 Şubat'tır. Tarihi elle dizen ya da Excel hücresini
    # dd.mm.yyyy biçimleyen satırın dosyasında İngilizce karşılığı (ay adı) da olmalı. 22 Aralık 2026: 10 projede sabitti.
    if depo in INGILIZCE or any(re.search(r'(^|/)i18n(-en\.js|/en\.json)$', f) for f in F):
        for f in F:
            if f.startswith(ATLA) or not re.search(r'\.(m?js|jsx|tsx?|vba|cs)$', f) or re.search(r'(^|/)(tests?|tools|araclar|vendor|dist|sablonlar|scripts|docs|ornek|demo)/|\.(test|spec|min)\.|i18n[^/]*\.m?js$|[Cc]hecks/', f):
                continue
            s = oku(os.path.join(d, f))
            if len(s) > 2_000_000 or not GUN_AY.search(s) or AY_ADLI.search(s):
                continue
            i = next((n for n, l in enumerate(s.splitlines(), 1) if GUN_AY.search(l) and not re.match(r'\s*(//|\*|#|\')', l)), None)
            if i:
                b('orta', 'en-gun-ay', 'İngilizce sürümde tarih gg.aa sırasıyla yazılıyor; İngilizcede ay adıyla yaz (2 Mar 2026)', f'{f}:{i}')

    # --- pipefail altında "docker ps | grep -q": grep ilk eşleşmede çıkar, docker yazamayıp hata verir, bulunan şey "yok" sayılır.
    # 24 Aralık 2026: gece yedeği yoğun anda çalışan uygulamayı sessizce atlayabiliyordu.
    for f in F:
        if f.endswith('.sh') and not f.startswith(ATLA) and 'pipefail' in (t := re.sub(r'(?m)^\s*#.*$', '', oku(os.path.join(d, f)))):
            if re.search(r'docker\S* (ps|images|logs)\b[^|\n]*(2>&1 *)?\| *grep -[a-zA-Z]*q', t):
                b('orta', 'pipefail-grep', 'pipefail altında "docker … | grep -q" çalışanı yok sayabilir: çıktıyı değişkene al, grep -q <<<"$X"', f)

    # --- Yazılmış ama hiçbir iş akışının çalıştırmadığı test dosyası: yeşil görünür, hiçbir şeyi korumaz
    for f in kosmayan_testler(d, F):
        b('orta', 'kosmayan-test', 'Test dosyasını hiçbir iş akışı ya da paket betiği çalıştırmıyor', f)

    # --- Cloudflare: başlık dosyası ve yayımlanan klasör
    wr = oku(os.path.join(d, 'wrangler.jsonc')) + oku(os.path.join(d, 'wrangler.toml'))
    if wr:
        kaynak = hdr + ''.join(oku(os.path.join(d, f)) for f in F if re.search(r'worker/.*\.(ts|js)$', f))
        for k in ('X-Content-Type-Options', 'Strict-Transport-Security', 'Referrer-Policy', 'Permissions-Policy'):
            if k not in kaynak:
                b('düşük', 'baslik', f'{k} başlığı yok (_headers ya da Worker)')
        if 'frame-ancestors' not in kaynak and 'X-Frame-Options' not in kaynak:
            b('düşük', 'baslik', 'Çerçevelenme kapalı değil (frame-ancestors / X-Frame-Options)')
        wj = jsonc_coz(oku(os.path.join(d, 'wrangler.jsonc'))) if os.path.isfile(os.path.join(d, 'wrangler.jsonc')) else None
        for s_ in (onizleme_sorunlari(wj) if isinstance(wj, dict) else []):
            b('orta', 'onizleme-ayar', s_, 'wrangler.jsonc')
        m = re.search(r'"directory"\s*:\s*"\./?"', wr)
        if m:
            satir = [l.strip() for l in oku(os.path.join(d, '.assetsignore')).splitlines() if l.strip() and not l.strip().startswith('#')]
            # Beyaz liste: "*" her şeyi dışlar; yalnız "!klasör" ile açılanlar yayımlanır.
            beyaz = '*' in satir
            acik = {l[1:].strip('/').split('/')[0] for l in satir if l.startswith('!')}
            for x in ('.git', '.github', 'node_modules', 'tools', 'tests'):
                kapali = x in satir or x + '/' in satir or (beyaz and x not in acik)
                if os.path.exists(os.path.join(d, x)) and not kapali:
                    b('orta', 'assetsignore', f'Depo kökü yayımlanıyor ama .assetsignore "{x}" içermiyor')

    # --- Excel'de Power Query yüklemesini betikle başlatma (hata defteri: "Power Query yüklemesi betikle (COM)
    # başlatılınca Excel dakikalarca takıldı", Bütçe #23). Kurulum betiği yalnız yapıyı kurar; veriyi kullanıcı
    # Excel'in Veri › Tümünü Yenile'siyle yükler. Yorum satırları sayılmaz.
    for f in F:
        if f.startswith(ATLA + ('araclar/guvenlik/',)) or not f.lower().endswith(('.ps1', '.vbs', '.bas', '.py')):
            continue
        for i, l in enumerate(oku(os.path.join(d, f)).splitlines(), 1):
            if re.match(r"\s*(#|'|rem\b|//)", l, re.I):
                continue
            if re.search(r'\.Connections\.Add2\s*\(|\.RefreshAll\s*\(|\.(Connections|QueryTables|ListObjects)\b[^\n]*\.Refresh\b', l):
                b('orta', 'excel-com-yukleme', 'Power Query/veri modeli yüklemesi betikle (COM) başlatılıyor; Excel beklemede takılır. '
                  'Yapıyı kur, veriyi kullanıcı Veri › Tümünü Yenile ile yüklesin', f'{f}:{i}')

    # --- Olay döngüsünü kilitleyen iş (hata defteri: "Ara katman küresel kilidi olay döngüsünde bekledi: statik dosyalar bile
    # durdu", Emanet 20 Aralık 2026; aynı sınıf: Kalkan ve Zimmet'te scryptSync, Aralık 2026). Tek iş parçacıklı döngü
    # (Python async def, Node istek işleyicisi) kilit beklerken ya da senkron şifre özeti hesaplarken o süreçteki BÜTÜN
    # istekler, sağlık denetimi dahil, bekler. Python: async def gövdesinde kilit `with`'i, time.sleep, hashlib.scrypt/
    # pbkdf2_hmac. Node: sunucu kodunda scryptSync/pbkdf2Sync. Başlangıç kodu gibi bilinçli kullanım satırına
    # "olay-dongusu-izinli" yorumuyla (neden yazılarak) işaretlenir. Testler ve araçlar sayılmaz.
    for f, yerler in olay_dongusu_engelleri(d, F):
        for yer, ne in yerler:
            b('orta', 'olay-dongusu', f'Olay döngüsünde engelleyen iş ({ne}): bu sürerken süreçteki bütün istekler bekler. '
              'İş parçacığına al (Python: run_in_threadpool / anyio.to_thread; Node: await scrypt / worker)', yer)

    # --- ffmpeg standart girdiyi okur; arka planda ya da betikte -nostdin olmadan çağrılınca durur
    # (hata defteri: "Arka planda ffmpeg hiç bitmedi"). Çağrı satırı ve sonraki 3 satırda -nostdin aranır.
    for f in F:
        if f.startswith(ATLA + ('araclar/guvenlik/',)) or not f.endswith(('.py', '.sh', '.mjs', '.js', '.ts', '.ps1', '.yml', '.yaml')):
            continue
        satirlar = oku(os.path.join(d, f)).splitlines()
        for i, l in enumerate(satirlar):
            if re.match(r'\s*(#|//)', l):
                continue
            if re.search(r"""(["'`]ffmpeg["'`]|(^|[\s;&|(])ffmpeg\s+-)""", l) and not re.search(r'''ffmpeg["'`]?,?\s*["'`]?-(version|encoders|codecs|filters)\b|which ffmpeg|command -v ffmpeg''', l):
                pencere = '\n'.join(satirlar[i:i + 4])
                # Girdi standart girdiden (boru) geliyorsa terminal okunmaz: '-i', '-' ya da pipe:0
                if '-nostdin' not in pencere and not re.search(r"""-i['\"]?,?\s*['\"]?(-|pipe:0?)['\"\s,\]]""", pencere):
                    b('orta', 'ffmpeg-stdin', 'ffmpeg -nostdin olmadan çağrılıyor; arka planda girdi beklerken takılır', f'{f}:{i + 1}')

    # --- JavaScript riskleri
    for f in F:
        if not f.endswith(('.js', '.mjs', '.ts', '.tsx', '.jsx')) or f.startswith(ATLA + ('tests/', 'test/', 'tools/', 'araclar/')) or '.min.' in f or '/pyodide/' in f:
            continue
        t = oku(os.path.join(d, f))
        if re.search(r'postMessage\([^)]*,\s*["\']\*["\']', t):
            b('orta', 'postmessage', 'postMessage hedefi "*"', f)
        if re.search(r"addEventListener\(\s*['\"]message['\"]", t) and not re.search(r'\.origin\b|\.source\b', t):
            b('orta', 'message-origin', 'message dinleyicisi gönderen kaynağı denetlemiyor', f)

    # --- Docker
    df = oku(os.path.join(d, 'Dockerfile'))
    if df:
        if not re.search(r'^USER\s+(?!root\b)\S+', df, re.M):
            b('YÜKSEK', 'docker-root', 'Konteyner root olarak çalışıyor (USER yok)', 'Dockerfile')
        if 'HEALTHCHECK' not in df:
            b('düşük', 'docker-saglik', 'HEALTHCHECK yok', 'Dockerfile')
        for img in re.findall(r'^FROM\s+(\S+)', df, re.M):
            if ':' not in img or img.endswith(':latest'):
                b('orta', 'docker-surum', f'Taban imaj sürümü sabit değil: {img}', 'Dockerfile')
    # 21 Aralık 2026: "node:26-bookworm-slim" gibi yalnız ana sürümlü etiket VPS'in önbelleğinde CVE'li yamada kalabiliyordu
    # (10 depo node:26.15.1-bookworm-slim'e sabitlendi). Yama sabit + Dependabot docker güncellemesi birlikte gerekir.
    dockerfilelar = [f for f in F if re.search(r'(^|/)Dockerfile(\.[\w.-]+)?$', f) and not f.startswith(ATLA)]
    for f in dockerfilelar:
        for img in re.findall(r'^FROM\s+(?:--\S+\s+)*(\S+)', oku(os.path.join(d, f)), re.M | re.I):
            m = re.match(r'(?:docker\.io/)?(?:library/)?node:([^@\s]+)$', img)
            if m and not re.match(r'\d+\.\d+\.\d+', m.group(1)):
                b('orta', 'docker-yama', f'Node taban imajı yama düzeyinde sabit değil: {img} (ör. node:26.15.1-bookworm-slim)', f)
    if dockerfilelar and os.path.exists(os.path.join(d, '.github/dependabot.yml')) and \
            not re.search(r'package-ecosystem:\s*["\']?docker["\']?\s*$', oku(os.path.join(d, '.github/dependabot.yml')), re.M):
        b('düşük', 'dependabot-docker', 'Dockerfile var ama dependabot.yml docker ekosistemini izlemiyor: sabit yama eskir', '.github/dependabot.yml')
    try:
        import yaml
    except ImportError:
        yaml = None
    def node_imaji(dc, s):
        """Hizmetin imajı Node mu? build bağlamındaki Dockerfile'a, build yoksa compose'un yanındaki Dockerfile'a bakılır."""
        kok = os.path.dirname(dc)
        b_ = s.get('build')
        if isinstance(b_, dict):
            yol = os.path.join(kok, str(b_.get('context', '.')), str(b_.get('dockerfile', 'Dockerfile')))
        elif b_ is not None:
            yol = os.path.join(kok, str(b_), 'Dockerfile')
        else:
            yol = os.path.join(kok, 'Dockerfile')
        yol = os.path.normpath(os.path.join(d, yol))
        return os.path.isfile(yol) and bool(re.search(r'^FROM\s+\S*node:', oku(yol), re.M))
    for dc in [f for f in F if re.search(r'(^|/)(docker-)?compose[^/]*\.ya?ml$', f)]:
        t = oku(os.path.join(d, dc))
        if not yaml:
            continue
        y = yaml.safe_load(t) or {}
        if dc.startswith('deploy/') and not y.get('name'):
            b('orta', 'compose-ad', 'deploy/ altındaki compose dosyasında proje adı (name:) yok; başka uygulamayla çakışır', dc)
        for ad, s in (y.get('services') or {}).items():
            img = str(s.get('image', '')) + str(s.get('build', ''))
            vekil = 'caddy' in ad or 'caddy' in img
            veritabani = 'postgres' in img or 'redis' in img
            so = ' '.join(map(str, s.get('security_opt') or []))
            if 'no-new-privileges' not in so:
                b('orta', 'compose-nnp', f'{ad}: no-new-privileges yok', dc)
            if not veritabani and 'ALL' not in (s.get('cap_drop') or []):
                b('orta', 'compose-cap', f'{ad}: cap_drop ALL yok', dc)
            if not (vekil or veritabani) and not s.get('read_only'):
                b('düşük', 'compose-ro', f'{ad}: salt okunur kök dosya sistemi (read_only) yok', dc)
            if not (vekil or veritabani) and not s.get('init'):
                b('düşük', 'compose-init', f'{ad}: init: true yok (uygulama PID 1 olur, bitmiş alt süreçler zombie olarak birikir)', dc)
            if not (s.get('mem_limit') or (s.get('deploy') or {}).get('resources')):
                b('düşük', 'compose-bellek', f'{ad}: bellek sınırı yok', dc)
            if not (s.get('logging') or {}).get('options', {}).get('max-size'):
                b('düşük', 'compose-kayit', f'{ad}: kayıt boyutu sınırı yok', dc)
            # Node yığın tavanı (10 Aralık 2026, Arıza Defteri): tavan yazılmazsa Node sınırı sunucu belleğine göre
            # seçer (256 MB'lık kapta 262 MB), belleği geç toplar ve kap sınıra vurur. Kap sınırının en çok %80'i.
            if s.get('mem_limit') and node_imaji(dc, s):
                ortam = s.get('environment') or {}
                if isinstance(ortam, list):
                    ortam = dict(str(x).split('=', 1) for x in ortam if '=' in str(x))
                m = re.search(r'--max-old-space-size=(\d+)', str(ortam.get('NODE_OPTIONS', '')))
                lim = str(s['mem_limit']).lower(); sayi = float(re.match(r'[\d.]+', lim).group())
                sinir_mb = sayi * 1024 if lim.endswith('g') else sayi / 1048576 if lim.isdigit() else sayi
                if not m:
                    b('orta', 'compose-node-tavan', f'{ad}: NODE_OPTIONS --max-old-space-size yok (kap sınırı {int(sinir_mb)} MB; tavan sınırın ~%65\'i olmalı)', dc)
                elif int(m.group(1)) > 0.8 * sinir_mb:
                    b('orta', 'compose-node-tavan', f'{ad}: Node tavanı {m.group(1)} MB, kap sınırının %80\'inden büyük ({int(sinir_mb)} MB)', dc)
            for p in s.get('ports') or []:
                p = str(p)
                if not vekil and not p.startswith('127.'):
                    b('YÜKSEK', 'compose-port', f'{ad}: port tüm arayüzlere açık ({p})', dc)
    for cf in [f for f in F if os.path.basename(f) == 'Caddyfile']:
        t = oku(os.path.join(d, cf))
        if 'reverse_proxy' in t:
            for k in ('Strict-Transport-Security', 'X-Content-Type-Options', '-Server'):
                if k not in t:
                    b('düşük', 'caddy-baslik', f'Caddy: {k} yok', cf)

    # --- Uygulama katmanı (2. derin tur, Kasım 2026): bulunan açık türleri geri gelmesin
    kod = [f for f in F if f.endswith(('.js', '.mjs', '.cjs', '.ts', '.tsx', '.jsx', '.html')) and not f.endswith(IKILI)
           and not f.startswith(ATLA) and not f.startswith(('tests/', 'test/', 'docs/', 'ders/')) and '/tests/' not in f
           and '.test.' not in f and '/lib/' not in f and '/vendor/' not in f]
    # CSV formül koruması depoda bir yerde varsa (ortak hücre işlevi, ör. WDL util.csvCell) indirme yapan dosya ayrıca aranmaz.
    _formul_korumasi = re.compile(r'csvSafe\(|\[=\+(\\-|-)?@|\[=\+@|\^\[=\+\\?-@')
    _korumali_depo = any(_formul_korumasi.search(oku(os.path.join(d, x))) for x in kod)
    for f in kod:
        t = oku(os.path.join(d, f))
        # Türü işleve argüman olarak geçen indirme de (WDL: downloadText(metin, 'a.csv', 'text/csv'), 19 Aralık 2026);
        # tırnak kaçışı başka dosyadaki ortak işlevde olabilir.
        if not _korumali_depo and re.search(r'''[(,]\s*['"]text/csv(;[^'"]*)?['"]\s*\)''', t) and not re.search(r'''type\s*:\s*['"]text/csv|data:text/csv''', t):
            b('orta', 'csv-formul', 'CSV dışa aktarımında formül koruması yok (=, +, -, @ ile başlayan hücre Excel’de formül olur)', f)
        # Yalnız gerçek CSV indirmesi (Blob türü ya da data: adresi). Kesit Power BI'daki Power Query benzetiminde
        # "text/csv" bir dosya türü metni olarak geçer, indirme değildir (yanlış alarm, 23 Kasım 2026).
        if re.search(r'''type\s*:\s*['"]text/csv|data:text/csv''', t) and re.search(r"""replace\(/"/g,\s*['"]""['"]\)""", t) and 'csvSafe(' not in t and not re.search(r'\[=\+(\\-|-)?@|\[=\+@', t):
            b('orta', 'csv-formul', 'CSV dışa aktarımında formül koruması yok (=, +, -, @ ile başlayan hücre Excel’de formül olur)', f)
        if re.search(r'DecompressionStream\([^)]*\)\)\)\.arrayBuffer\(\)', t):
            b('orta', 'zip-sinir', 'Sıkıştırılmış veri sınırsız açılıyor (zip bombası); akışla okuyup boyutu sınırla', f)
        if 'new BrowserWindow' in t and 'setPermissionRequestHandler' not in t:
            b('orta', 'electron-izin', 'Electron: setPermissionRequestHandler yok; kamera, konum, bildirim izinleri sorgusuz verilir', f)
        if re.search(r'(JSON\.parse|b64Oku|atob)\([^)]*location\.hash', t) and 'localStorage.setItem' in t and 'document.referrer' not in t:
            b('orta', 'hash-kayit', 'Adresin # kısmıyla gelen veri tarayıcı kaydına yazılıyor, kaynağı doğrulanmıyor (hazırlanmış bağlantı)', f)
        if re.search(r"""searchParams\.get\(['"]error_description['"]\)""", t):
            b('düşük', 'hata-yansitma', 'Kimlik sağlayıcının error_description metni sayfaya yazılıyor olabilir (sahte uyarı)', f)
        if 'innerHTML' in t or 'insertAdjacentHTML' in t:
            for m in re.finditer(r'\s(?:data-[\w-]+|id|value|href|src)="[^"$`<>]*\$\{(?!esc\(|escapeHtml\(|escAttr\(|encodeURIComponent\()([A-Za-z_$][\w$]*\.(?:id|at|key|raw|name|ad|url))\}', t):
                b('orta', 'oznitelik-kacis', f'Kayıttan gelen değer HTML özniteliğine kaçışsız yazılıyor: {m.group(1)} (içe aktarılan veriyle XSS)', f)
                break
    sunucu_kodu = [f for f in F if f.endswith(('.js', '.mjs', '.ts')) and not f.endswith(IKILI) and '.test.' not in f
                   and not f.startswith(('node_modules/', 'vendor/', 'dist/', 'tests/', 'test/', 'examples/'))
                   and re.search(r'(^|/)(server|lib|api|worker)/', f)]
    for f in sunucu_kodu:
        if re.search(r'''(password|parola|sifre|passwordHash)\(\s*["'][^"'\s]{6,}["']\s*\)''', oku(os.path.join(d, f))):
            b('orta', 'sabit-parola', 'Sabit başlangıç parolası koddan atanıyor; şirket kurulumunda gizli değerden gelmeli', f)
    for f in [f for f in F if f.endswith('.sh')]:
        t = oku(os.path.join(d, f))
        if re.search(r'pg_dump(all)?\b', t) and 'umask 0' not in t:
            b('orta', 'yedek-umask', 'Yedek betiği umask 077 kullanmıyor; döküm sunucuda herkesçe okunur', f)
        if re.search(r'pg_dump(all)?\b', t) and 'rclone copy' in t and 'crypt' not in t:
            b('orta', 'yedek-sifre', 'Yedek uzak depoya istemci tarafında şifrelenmeden gidiyor (rclone crypt)', f)

    # --- Python (Kasım 2026, Nabız Analiz ile): aynı kalıp, Python karşılıkları
    for rq in [f for f in F if re.search(r'(^|/)requirements[^/]*\.txt$', f) and not f.startswith(ATLA)]:
        satirlar = [x.strip() for x in oku(os.path.join(d, rq)).splitlines()]
        paket = [x for x in satirlar if x and not x.startswith(('#', '-', '--')) and not x.startswith('\\')]
        gevsek = [x.split()[0] for x in paket if '==' not in x and not x.startswith('git+')]
        if gevsek:
            b('orta', 'pip-sabit', f'Sürümü sabitlenmemiş paket: {", ".join(gevsek[:5])}', rq)
        if paket and '--hash=' not in oku(os.path.join(d, rq)) and not rq.endswith('-dev.txt'):
            b('düşük', 'pip-ozet', 'Bağımlılıklar özetle (--hash) sabitlenmemiş; pip-compile --generate-hashes ve pip install --require-hashes', rq)
    py = [f for f in F if f.endswith('.py') and not f.startswith(ATLA) and not f.startswith(('tests/', 'test/', 'docs/', 'araclar/', 'tools/'))
          and '/tests/' not in f and not os.path.basename(f).startswith('test_')]
    for f in py:
        t = oku(os.path.join(d, f))
        if re.search(r'yaml\.load\((?![^)]*SafeLoader)', t):
            b('orta', 'py-yaml', 'yaml.load güvenli yükleyicisiz (yaml.safe_load kullan)', f)
        if re.search(r'pickle\.loads?\(|marshal\.loads?\(', t):
            b('orta', 'py-pickle', 'pickle/marshal ile dışarıdan veri açmak kod çalıştırır', f)
        if re.search(r'shell\s*=\s*True', t):
            b('orta', 'py-shell', 'subprocess shell=True (komut enjeksiyonu riski)', f)
        if re.search(r'verify\s*=\s*False', t):
            b('orta', 'py-tls', 'TLS sertifika doğrulaması kapalı (verify=False)', f)
        if re.search(r'(debug\s*=\s*True|reload\s*=\s*True)', t) and re.search(r'uvicorn|FastAPI|Flask|Starlette', t):
            b('orta', 'py-debug', 'Hata ayıklama/yeniden yükleme açık (debug/reload=True)', f)
        if re.search(r'allow_origins\s*=\s*\[\s*["\']\*', t):
            b('orta', 'py-cors', 'CORS her kaynağa açık (allow_origins=["*"])', f)
        if re.search(r'forwarded_allow_ips\s*=\s*["\']\*', t):
            b('orta', 'py-vekil', 'Her adresten gelen X-Forwarded-For güvenilir sayılıyor (forwarded_allow_ips="*")', f)
        if re.search(r'FastAPI\(', t) and not re.search(r'docs_url\s*=\s*None', t):
            b('düşük', 'py-docs', 'FastAPI /docs açık: Swagger dış CDN\'den betik yükler, CSP ile çakışır (docs_url=None, redoc_url=None, openapi_url=None)', f)

    # Sürüm bildirimi (Kesit): listedeki dosya özetleri tutmuyorsa CI düşer; göndermeden önce yakala.
    if 'release-manifest.json' in F:
        import hashlib
        try:
            man = json.loads(oku(os.path.join(d, 'release-manifest.json'))).get('files', {})
        except json.JSONDecodeError:
            man = {}
        for yol, ozet in man.items():
            p = os.path.join(d, yol)
            if os.path.exists(p) and hashlib.sha256(open(p, 'rb').read()).hexdigest() != ozet:
                b('orta', 'manifest-ozet', 'release-manifest.json özeti dosyayla tutmuyor (CI düşer)', yol)

    # --- Ortak ölçüm kapsamı (25 Kasım 2026): her depo için karar sunucu/olcum/kapsam.json'da.
    # Ölçülen depoda yükleyici ve projeler.json kaydı olmalı; "veri dışarı gitmez" sözü veren depoda ölçüm adresi hiç geçmemeli.
    kap = KAPSAM.get('olculen', {}), KAPSAM.get('soz', {}), KAPSAM.get('diger', {})
    anahtar = {k.lower(): k for sozluk in kap for k in sozluk}
    ad = anahtar.get(depo.lower())
    # docs/ çoğu depoda belgedir ama bazı statik uygulamalar oradan yayımlanır (Kesit Excel, Kesit İstatistik:
    # docs/index.html). Ölçüm kararı için docs/ içindeki kod ve sayfalar da sayılır (21 Aralık 2026); .md zaten dışarıda.
    uygulama = [f for f in F if f.endswith(('.js', '.mjs', '.cjs', '.ts', '.tsx', '.html', '.json', '.jsonc', '.py'))
                and not f.startswith(ATLA + ('tests/', 'test/', 'tools/', 'araclar/')) and not f.endswith(IKILI)]
    olcum_dosya = [f for f in uygulama if re.search(r'\bolcum\.ysfdurak\.com\b', yorum_satirsiz(oku(os.path.join(d, f)), f))]
    if ad is None:
        b('orta', 'olcum-karar', 'Ölçüm kararı yok: sunucu/olcum/kapsam.json içinde "olculen" (proje kimliğiyle) ya da gerekçeyle "soz"/"diger" altına ekle', 'sunucu/olcum/kapsam.json')
    elif ad in kap[0]:
        kimlik = kap[0][ad]
        if not olcum_dosya:
            b('orta', 'olcum-eksik', 'Ölçülen proje ama ölçüm yükleyicisi yok (olcum.ysfdurak.com/olcum.js)')
        elif not any(re.search(r'[\'"]' + re.escape(kimlik) + r'[\'"]', oku(os.path.join(d, f))) for f in olcum_dosya + [f for f in uygulama if f.endswith(('.json', '.jsonc'))]):
            b('orta', 'olcum-kimlik', f'Ölçüm yükleyicisinde proje kimliği "{kimlik}" bulunamadı', olcum_dosya[0])
        if kimlik not in PROJELER:
            b('orta', 'olcum-kayit', f'"{kimlik}" sunucu/olcum/projeler.json içinde yok: servis olayları reddeder', 'sunucu/olcum/projeler.json')
    elif ad in kap[1]:
        for f in olcum_dosya:
            b('YÜKSEK', 'olcum-soz', f'"Veri dışarı gitmez" sözü veren projede ölçüm adresi var ({kap[1][ad]})', f)
    elif kap[2][ad].startswith('KARAR BEKLİYOR'):
        b('düşük', 'olcum-karar', kap[2][ad], 'sunucu/olcum/kapsam.json')

    # --- Bağımlılık açıkları
    # npm audit okunamazsa (ağ, kayıt, bozuk çıktı, zaman aşımı) depo "temiz" sayılmaz: denetim tamamlanamadı olarak raporlanır.
    if audit:
        for lock in [f for f in F if f.endswith(('package-lock.json', 'pnpm-lock.yaml')) and not f.startswith(ATLA)]:
            kl = os.path.join(d, os.path.dirname(lock))
            try:
                # Kilit dosyasıyla aynı klasörün (ve kurulum/ altının) Dockerfile'ları
                on = os.path.dirname(lock)
                imajlar = [oku(os.path.join(d, f)) for f in F if os.path.basename(f) == 'Dockerfile'
                           and os.path.dirname(f) in (on, os.path.join(on, 'kurulum'))]
                r = subprocess.run(audit_komutu(lock, imajlar), cwd=kl, capture_output=True, text=True, timeout=180)
                j = json.loads(r.stdout)
                if 'error' in j or 'metadata' not in j:
                    raise ValueError((j.get('error') or {}).get('summary') or 'npm audit çıktısında özet yok')
                kabul = kabul_edilen_danismalar(depo, lock)
                v = audit_say(j.get('vulnerabilities', {}), kabul) if kabul else j['metadata'].get('vulnerabilities', {})
            except (json.JSONDecodeError, ValueError, subprocess.TimeoutExpired, OSError) as e:
                EKSIK.append((depo, lock, str(e).splitlines()[0][:160] if str(e) else type(e).__name__))
                continue
            for sev, n in v.items():
                if n and sev in ('critical', 'high'):
                    b('YÜKSEK', 'npm-audit', f'npm audit: {n} {sev}', lock)
                elif n and sev == 'moderate':
                    b('orta', 'npm-audit', f'npm audit: {n} moderate', lock)
        # pip-audit: Python bağımlılıkları (kurulu değilse ya da okunamazsa denetim tamamlanamadı sayılır)
        for rq in [f for f in F if re.search(r'(^|/)requirements\.txt$', f) and not f.startswith(ATLA)]:
            ozetli = '--hash=' in oku(os.path.join(d, rq))
            try:
                r = subprocess.run(['pip-audit', '-r', rq, '--format', 'json', '--progress-spinner', 'off',
                                    *(['--require-hashes', '--disable-pip'] if ozetli else ['--no-deps', '--disable-pip'])],
                                   cwd=d, capture_output=True, text=True, timeout=300)
                j = json.loads(r.stdout)
                deps = j.get('dependencies', j) if isinstance(j, dict) else j
            except (json.JSONDecodeError, subprocess.TimeoutExpired, OSError) as e:
                EKSIK.append((depo, rq, (str(e).splitlines() or [type(e).__name__])[0][:160]))
                continue
            acikli = [x['name'] for x in deps if x.get('vulns')]
            if acikli:
                b('YÜKSEK', 'pip-audit', f'pip-audit: açığı olan paket: {", ".join(acikli[:5])}', rq)
    return depo, B


_OD_DISARI = re.compile(r'(^|/)(tests?|testler|tools?|araclar|scripts?|docs|sablonlar|node_modules|dist|Checks)/|\.test\.|(^|/)test_[^/]*\.py$|_test\.py$')
_OD_IZIN = 'olay-dongusu-izinli'


def olay_dongusu_engelleri(d, F):
    """[(dosya, [(yer, açıklama)])]: tek iş parçacıklı olay döngüsünü kilitleyen çağrılar (kural: olay-dongusu)."""
    import ast
    sonuc = []
    for f in F:
        if f.startswith(ATLA) or _OD_DISARI.search(f):
            continue
        if f.endswith('.py'):
            kaynak = oku(os.path.join(d, f))
            if 'async def' not in kaynak:
                continue
            try:
                agac = ast.parse(kaynak)
            except SyntaxError:
                continue
            satirlar = kaynak.splitlines()

            def izinli(*no):
                return any(0 < n <= len(satirlar) and _OD_IZIN in satirlar[n - 1] for n in no)

            yerler = []
            # Aynı dosyada kilit alan senkron işlevler: async gövdeden doğrudan çağrılmaları da aynı beklemedir
            # (Emanet: ara katman gunluk_kontrol() ve yerel_mi()'yi çağırıyordu, ikisi de içeride KILIT alıyordu).
            kilitli = {n.name for n in ast.walk(agac) if isinstance(n, ast.FunctionDef) and any(
                isinstance(w, ast.With) and any(re.search(r'(?i)(kilit|lock)\b', ast.unparse(i.context_expr).split('(')[0]) for i in w.items)
                for w in ast.walk(n))}

            def gez(dugum, fonk):
                """fonk: içinde bulunulan async def. İç içe senkron işlev, sınıf ve lambda atlanır (iş parçacığında çalışabilir)."""
                for c in ast.iter_child_nodes(dugum):
                    if isinstance(c, (ast.FunctionDef, ast.Lambda, ast.ClassDef)):
                        continue
                    if isinstance(c, ast.AsyncFunctionDef):
                        gez(c, c)
                        continue
                    if fonk is not None and isinstance(c, ast.With):
                        for it in c.items:
                            ad = ast.unparse(it.context_expr)
                            if re.search(r'(?i)(kilit|lock)\b', ad.split('(')[0]) and not izinli(c.lineno, fonk.lineno):
                                yerler.append((f'{f}:{c.lineno}', f'async {fonk.name} içinde `with {ad}`'))
                    if fonk is not None and isinstance(c, ast.Call):
                        ad = ast.unparse(c.func)
                        if ad in ('time.sleep', 'hashlib.scrypt', 'hashlib.pbkdf2_hmac') and not izinli(c.lineno, fonk.lineno):
                            yerler.append((f'{f}:{c.lineno}', f'async {fonk.name} içinde {ad}()'))
                        elif ad in kilitli and not izinli(c.lineno, fonk.lineno):
                            yerler.append((f'{f}:{c.lineno}', f'async {fonk.name} içinde {ad}() (içeride kilit alıyor)'))
                    gez(c, fonk)

            gez(agac, None)
            if yerler:
                sonuc.append((f, sorted(set(yerler))))
        elif f.endswith(('.js', '.mjs', '.cjs', '.ts')) and not f.endswith('.d.ts'):
            kaynak = oku(os.path.join(d, f))
            if 'Sync(' not in kaynak:
                continue
            yerler = []
            for i, l in enumerate(kaynak.splitlines(), 1):
                if re.match(r'\s*(//|\*)', l) or _OD_IZIN in l:
                    continue
                m = re.search(r'\b(scryptSync|pbkdf2Sync)\s*\(', l)
                if m:
                    yerler.append((f'{f}:{i}', f'{m.group(1)}()'))
            if yerler:
                sonuc.append((f, yerler))
    return sonuc


def github(yol):
    """GitHub REST API'den JSON okur (GITHUB_TOKEN varsa kimlikli; yoksa saatte 60 istek sınırı)."""
    istek = urllib.request.Request('https://api.github.com/' + yol, headers={'Accept': 'application/vnd.github+json'})
    if os.environ.get('GITHUB_TOKEN'):
        istek.add_header('Authorization', 'Bearer ' + os.environ['GITHUB_TOKEN'])
    with urllib.request.urlopen(istek, timeout=30) as y:
        return json.load(y)


def derleme(depo, sahip='ysfdurak', oku_=github):
    """Varsayılan daldaki son commit'in Cloudflare derlemelerini (Workers Builds kontrolleri) denetler.

    Neden (26 Kasım 2026): derleme anahtarı geçersiz kalınca ivme ve ysfdurak.com derlemeleri kırıldı. Cloudflare
    başarısız derlemeyi yayınlamadığı için site eski sürümle çalışmaya devam etti; sağlık kontrolü yeşil kaldı ve
    kimseye haber gitmedi. Kırmızı derleme artık bulgudur. Workers Builds kullanmayan depoda kontrol yoktur, bulgu da yok."""
    B = []
    try:
        dal = oku_(f'repos/{sahip}/{depo}')['default_branch']
        kontroller = oku_(f'repos/{sahip}/{depo}/commits/{dal}/check-runs?per_page=100')['check_runs']
    except Exception as e:  # ağ, yetki, sınır: sonuç "temiz" sayılmaz
        EKSIK.append((depo, 'Workers Builds', (str(e).splitlines() or [type(e).__name__])[0][:160]))
        return B
    for k in kontroller:
        if not k.get('name', '').startswith('Workers Builds'):
            continue
        sonuc = k.get('conclusion') or k.get('status')
        if sonuc in ('failure', 'timed_out', 'cancelled', 'action_required', 'startup_failure'):
            ad = k['name'].split(':', 1)[-1].strip()
            tarih = (k.get('completed_at') or '')[:10]
            B.append(('orta', 'cf-derleme', f'Cloudflare derlemesi başarısız: {ad} ({dal}, {tarih}); site eski sürümde kalıyor', k.get('html_url', '')))
    return [x for x in B if not istisna_mi(depo, x[1], x[3])]


def secenek(ad):
    """--ad=deger biçimindeki seçeneği döndürür."""
    for a in sys.argv[1:]:
        if a.startswith(f'--{ad}='):
            return a.split('=', 1)[1]
    return None


def liste(yol):
    if not yol or not os.path.exists(yol):
        return []
    return [x.strip() for x in open(yol, encoding='utf-8') if x.strip() and not x.startswith('#')]


def main():
    """Çıkış kodu: 0 temiz · 1 orta/YÜKSEK bulgu · 2 tarama tamamlanamadı (depo atlandı ya da denetim okunamadı)."""
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    audit = '--audit' in sys.argv
    beklenen = liste(secenek('beklenen'))
    atlanan = liste(secenek('atlanan'))
    toplam = Counter()
    # --yalniz=actions- : yalnız bu önekli kurallar; --dal=kaynak : başlıkta dal adı. Kaynak dallarında ders içeriği ve üretici betikler var,
    # bütün kurallar bilerek yazılmış güvensiz örneklerde boş alarm verir (Kesit Python, 23 Aralık 2026); iş akışları ise orada da koşar.
    yalniz, dal = secenek('yalniz'), secenek('dal')
    satir = ['# Portföy güvenlik taraması' + (f': {dal} dalları' if dal else ''), '', f'Kurallar ve gerekçeleri: `docs/GUVENLIK_TEMELI.md`. İstisnalar: `araclar/guvenlik/istisnalar.json`.', '']
    taranan, oncelikli = [], []
    for d in args:
        depo, B = tara(d, audit)
        if yalniz:
            B = [x for x in B if x[1].startswith(yalniz)]
        if '--derleme' in sys.argv:
            B += derleme(depo)
        taranan.append(depo)
        toplam.update(s for s, *_ in B)
        oncelikli += [(depo, s, m, y) for s, k, m, y in B if s == 'YÜKSEK' or (s == 'orta' and k in ONCELIKLI)
                      or (k == 'kopya-sapma' and not re.search(r'(^|/)(tests?|testler)/', y or ''))]
        if not B:
            satir.append(f'- **{depo}**: temiz' + (' (bağımlılık denetimi tamamlanamadı, aşağıya bak)' if any(e[0] == depo for e in EKSIK) else ''))
            continue
        satir.append(f'- **{depo}**: {len(B)} bulgu')
        grup = Counter((s, m) for s, k, m, y in B)
        yerler = {}
        for s, k, m, y in B:
            yerler.setdefault((s, m), []).append(y)
        for (s, m), n in sorted(grup.items(), key=lambda x: SIRA.index(x[0][0])):
            ys = [y for y in yerler[(s, m)] if y][:3]
            satir.append(f'  - [{s}] {m}' + (f' ×{n}' if n > 1 else '') + (f' — `{"`, `".join(ys)}`' if ys else ''))
    if oncelikli:   # 21 Aralık 2026'dan sonra 50 satırlık listede ürün kodundaki bozukluk test kopyalarının arasında kayboldu
        satir[3:3] = ['', '## Önce bunlar', ''] + [f'- **{d}** [{s}] {m}' + (f' — `{y}`' if y else '') for d, s, m, y in oncelikli] + ['', '## Bütün bulgular']
    eksik_depo = [x for x in beklenen if x not in taranan and x not in atlanan]
    satir += ['', '## Kapsam', '',
              f'- Beklenen: {len(beklenen)} depo' if beklenen else '- Beklenen: liste verilmedi',
              f'- Taranan: {len(taranan)} depo',
              f'- Atlanan (klonlanamadı): {len(atlanan)}' + (f' — {", ".join(atlanan)}' if atlanan else ''),
              ]
    if eksik_depo:
        satir.append(f'- Listede olup taranmayan: {", ".join(eksik_depo)}')
    if SURESI_DOLAN:
        satir += ['', '## Süresi dolan istisnalar (yeniden değerlendir)', '']
        satir += [f'- **{d}** `{k}` ({y or "tüm depo"}): bitiş {b}' for d, k, y, b in SURESI_DOLAN]
        toplam['orta'] += len(SURESI_DOLAN)
    if EKSIK:
        satir += ['', '## Denetim tamamlanamadı', '']
        satir += [f'- **{d}** `{y}`: {n}' for d, y, n in EKSIK]
    eksik = bool(atlanan or eksik_depo or EKSIK)
    satir += ['', 'Özet: ' + (', '.join(f'{k} {toplam[k]}' for k in SIRA if toplam[k]) if toplam else 'bulgu yok')
              + (' · DENETİM TAMAMLANAMADI: sonuç "temiz" sayılmaz' if eksik else '')]
    print('\n'.join(satir))
    sys.exit(2 if eksik else 1 if toplam['YÜKSEK'] or toplam['orta'] else 0)


if __name__ == '__main__':
    main()
