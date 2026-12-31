#!/usr/bin/env python3
"""Hata defterinin depolar arası denetimleri (19 Aralık 2026, kullanıcı kararı M1 ve M4).

  koruma-ci   **Koruma:** satırında adı geçen test dosyası projenin ana dalında var ve bir CI işinde gerçekten koşuyor mu?
              Neden: Zaman Etüdü'nde beş kayıt `Web/tests/e2e_chrome.py` ile "korunuyor" görünüyordu; dosya hiçbir iş
              akışında çalışmıyordu.
  duzeltme    **Düzeltme:** satırının gösterdiği PR (depo#12, PR #12, .../pull/12) ya da dal ana dala girmiş mi?
              Neden: Ölçü Eleği #29, Bütçe #49 ve Sırdaş #32 "düzeltildi" kaydıyla haftalarca birleşmeden kaldı.

Bugünkü aykırılıklar tools/hata-defteri-taban.json'da tutulur ve kırmızı sayılmaz; yalnız yeni aykırılık kırmızıdır. Taban
yalnız küçülür (`python3 tools/hata-defteri-kontrol.py --canli --taban`). Ağ yoksa ya da depo okunamıyorsa (gizli depo)
kırmızı değil, "bakılamadı" sayısıyla raporlanır: sessizlik başarı sayılmaz.

Kaynak: CI'da her depo sığ ve blobsuz klonlanır (API kotası harcamaz); PR durumu GitHub REST API'den (GITHUB_TOKEN).
Yerelde `--yerel /home/claude` verilirse klonlar yerine o klasördeki depoların origin/main'i okunur.
"""
import datetime
import fnmatch
import hashlib
import json
import os
import posixpath
import re
import subprocess
import tempfile
import urllib.error
import urllib.request

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABAN = os.path.join(KOK, 'tools', 'hata-defteri-taban.json')
SAHIP = 'ysfdurak'
TAKMA = {'ortak': 'ysfdurak.com', 'claude-ortami': 'ysfdurak.com', 'sentetik': 'sentetik-veri-atolyesi'}
# Kayıtlarda geçen kısa adlar: "Pusula #104" satırdaki projeye aittir, kaydın projesine değil (25 Aralık 2026).
KISA = {'arıza defteri': 'ariza-defteri', 'nabız analiz': 'nabiz-analiz', 'nabız': 'nabiz', 'pusula': 'pusula-is-takip', 'destek merkezi': 'destek-merkezi',
        'destek': 'destek-merkezi', 'diyalog atölyesi': 'diyalog-atolyesi', 'diyalog': 'diyalog-atolyesi', 'teşvik': 'tesvik-laboratuvari', 'aday': 'aday_atolyesi',
        'bütçe': 'butce-sapmasi-rapor-otomasyonu', 'butce': 'butce-sapmasi-rapor-otomasyonu', 'wdl': 'warehouse-decision-lab', 'kıvılcım': 'kivilcim-zihin-oyunlari',
        'ivme': 'ivme-oneri-kaizen', 'i̇vme': 'ivme-oneri-kaizen', 'termin': 'termin-olasiligi', 'sorgu haritası': 'sorgu-haritasi', 'kıyas': 'kiyas', 'sırdaş': 'sirdas',
        'duruş': 'durus-ergonomi', 'unite': 'unite-atolyesi', 'ünite': 'unite-atolyesi', 'video iş etüdü': 'video-zaman-etudu', 'ölçü eleği': 'measure-sieve'}
TESTVARI = re.compile(r'(^|/)(tests?|__tests__|e2e|Checks)/|(^|/)test_[^/]*$|_test\.[a-z]+$|\.(test|spec)\.[a-z]+$|(^|/)ekran\.json$|SelfTest\.cs$', re.I)
YOL = re.compile(r'^[\w.@-]+(/[\w.@-]+)*\.(py|js|mjs|cjs|ts|tsx|sh|json|ps1|cs)$')
YAPILMADI = re.compile(r'^\s*(yapılmadı|bilinçli ertelendi|ertelendi|düzeltilmedi|yok\b|karar bekliyor|kullanıcı kararı)', re.I)


# ---------- kayıtlar
def kayitlar(metin):
    """[(başlık, proje listesi, koruma, düzeltme)]"""
    sonuc = []
    for parca in re.split(r'\n### ', metin)[1:]:
        baslik = parca.split('\n', 1)[0].strip()
        et = re.search(r'^\*\*Etiket:\*\*.*?proje=([^·\n]*)', parca, re.M)
        proje = [p.strip() for p in et.group(1).split(',') if p.strip()] if et else []
        al = lambda ad: (re.search(rf'^\*\*{ad}:\*\*(.*)$', parca, re.M) or [None, ''])[1]
        sonuc.append((baslik, proje, al('Koruma'), al('Düzeltme')))
    return sonuc


def anahtar(tur, baslik, ek=''):
    return f'{tur}:' + hashlib.sha1(f'{baslik}|{ek}'.encode('utf-8')).hexdigest()[:12]


def depo_adi(p, depolar):
    p = TAKMA.get(p, p)
    return p if p in depolar else None


def koruma_yollari(koruma, proje, depolar):
    """Korumadaki test dosyaları: [(aday depolar, yol)]. 'zimmet/tests/a.js' → zimmet; 'tests/a.js' → kaydın projeleri."""
    sonuc = []
    for parca in re.findall(r'`([^`]+)`', koruma):
        yol = parca.split('›')[0].split('::')[0].strip().rstrip('.,)')
        if yol.endswith('tests/ekran') or yol.endswith('tests/ekran/'):
            yol = yol.rstrip('/') + '/ekran.json'
        if not YOL.match(yol) or not TESTVARI.search(yol) or yol.startswith('.github/'):
            continue
        ilk, _, kalan = yol.partition('/')
        d = depo_adi(ilk, depolar)
        if d and kalan:
            sonuc.append(([d], kalan))
        else:
            aday = [x for x in (depo_adi(p, depolar) for p in proje) if x]
            if aday:   # ortak araçların testleri (araclar/, sunucu/, sablonlar/) merkezde de aranır
                sonuc.append((list(dict.fromkeys(aday + ['ysfdurak.com'])), yol))
    return sonuc


# ---------- CI kapsamı
def npm_betikleri(komut, paket, gorulen=None):
    """Komutun çağırdığı npm betiklerinin metinleri (iç içe 'npm run x' dahil)."""
    gorulen = gorulen if gorulen is not None else set()
    betik = paket.get('scripts', {})
    adlar = re.findall(r'\b(?:npm|pnpm|yarn)\s+(?:--prefix\s+[^-\s]\S*\s+|--[a-z][\w-]*(?:=\S+)?\s+)*(?:run(?:-script)?\s+([\w:.-]+)|(test|t|it|cit)\b)', komut)
    sonuc = []
    for run, kisa in adlar:
        ad = run or 'test'
        if ad in betik and ad not in gorulen:
            gorulen.add(ad)
            sonuc.append(betik[ad])
            sonuc += npm_betikleri(betik[ad], paket, gorulen)
            for on in ('pre' + ad, 'post' + ad):
                if on in betik:
                    sonuc.append(betik[on])
    return sonuc


def ci_metinleri(dosyalar, oku):
    """[(taban klasör, metin)]: iş akışlarının kendisi ve çağırdıkları npm betikleri (paketin klasörüne göre)."""
    akislar = [f for f in dosyalar if re.match(r'\.github/workflows/[^/]+\.ya?ml$', f)]
    metin = [('', oku(f)) for f in akislar]
    hepsi = '\n'.join(m for _, m in metin)
    for pj in [f for f in dosyalar if f.endswith('package.json') and '/node_modules/' not in f and not f.startswith('node_modules/')]:
        try:
            paket = json.loads(oku(pj))
        except ValueError:
            continue
        taban = posixpath.dirname(pj)
        for b in npm_betikleri(hepsi, paket):
            metin.append((taban, b))
    # CI'ın çağırdığı kabuk betikleri (ör. npm test → bash scripts/test.sh): içindeki komutlar depo kökünden
    cagrilan = '\n'.join(m for _, m in metin)
    # ve test koşturucuları (aday: npm test → node scripts/test.mjs, klasörü kendisi gezer)
    kokler = [''] + sorted(set(re.findall(r'working-directory:\s*[\'"]?([\w./-]+)', hepsi)))   # python run_tests.py (working-directory: python)
    for sh in [f for f in dosyalar if f.endswith(('.sh', '.mjs', '.js', '.cjs', '.py')) and not TESTVARI.search(f)]:
        for k in kokler:
            g = sh[len(k) + 1:] if k and sh.startswith(k.rstrip('/') + '/') else sh if not k else None
            if g and re.search(rf'(?<![\w./-])(\./)?{re.escape(g)}\b', cagrilan):
                metin.append((posixpath.dirname(sh) if k else '', oku(sh), 'py' if sh.endswith('.py') else 'sh' if sh.endswith('.sh') else 'js'))
                break
    return metin


def kapsaniyor(yol, metinler):
    """Test dosyası bu CI metinlerinden biriyle koşuyor mu (doğrudan ad, klasör, glob ya da yolsuz koşucu)?"""
    ad = posixpath.basename(yol)
    tdil = 'py' if yol.endswith('.py') else 'js' if re.search(r'\.[cm]?[jt]sx?$', yol) else 'sh' if yol.endswith('.sh') else None
    for taban, m, *betik in metinler:
        if yol.endswith('ekran.json'):
            if 'ekran_testleri.py' in m and (ad in m or posixpath.dirname(yol) in m):
                return True
            continue
        if re.search(rf'(?<![\w.-]){re.escape(ad)}\b', m) or yol in m:
            return True
        kok = yol.rsplit('.', 1)[0]
        if yol.endswith('.cs') and (posixpath.basename(kok) in m or 'dotnet test' in m or 'dotnet run' in m and yol.split('/')[0] in m):
            return True
        # Klasör, glob ve yolsuz koşucu satır satır ve dile göre: "node --test tests/" klasördeki .py'yi koşturmaz
        dil = r'\b(pytest|unittest|python3?)\b' if yol.endswith('.py') else r'\b(node|npm|npx|vitest|jest|mocha|tsx|deno|bun)\b' if re.search(r'\.[cm]?[jt]sx?$', yol) else r'\bbash\b|\.sh\b' if yol.endswith('.sh') else r'(?!)'
        ayni_dil = betik and betik[0] == tdil   # aynı dildeki koşturucu betiğin her satırı (spawnSync(node, ['tests/' + f]))
        if any(kapsaniyor_satir(yol, taban, x) for x in m.splitlines() if ayni_dil or re.search(dil, x)):
            return True
    return False


def kapsaniyor_satir(yol, taban, m):
    """Tek komut satırı: argümanlar paketin klasörüne göre çözülür ('../tests/*.test.mjs')."""
    for arg in re.findall(r'''(?<![\w-])([\w.*@/-]*[\w*/])''', m):
        if '/' not in arg or not re.match(r'^(\.{1,2}/)*[\w@-][\w.@-]*(/[\w.*@-]+)*/?$', arg):   # yol biçimi: tests/, ../tests/*.test.mjs
            continue
        a = posixpath.normpath(posixpath.join(taban, arg)) + ('/' if arg.endswith('/') else '')
        if a.startswith('..'):
            continue
        if '*' in a and fnmatch.fnmatch(yol, a.replace('**/', '*')):
            return True
        if '*' not in a and '.' not in posixpath.basename(a.rstrip('/')) and len(a) > 2 and yol.startswith(a.rstrip('/') + '/'):
            return True
    goreli = yol[len(taban) + 1:] if taban and yol.startswith(taban + '/') else None if taban else yol
    if goreli is None:
        return False
    js = re.search(r'\.(test|spec)\.[cm]?[jt]sx?$|(^|/)tests?/.*\.[cm]?[jt]s$', goreli)
    if js and re.search(r'node\s+(--[\w-]+(=\S+)?\s+)*--test(\s+--[\w-]+(=\S+)?)*\s*($|&&|;|\||["\'])', m):
        return True
    if js and re.search(r'\b(vitest|jest)\b(?!\s+[\w./-]+\.[cm]?[jt]s)', m):
        return True
    py = goreli.endswith('.py') and re.search(r'(^|/)test_[^/]+\.py$|_test\.py$', goreli)
    if py:   # yolsuz pytest bütün test_*.py'leri toplar; yol verilmişse yukarıda klasör/ad olarak bakıldı
        for arg in re.findall(r'\bpytest\b([^|;&\n]*)', m):
            if not [t for t in arg.split() if not t.startswith('-') and ('/' in t or t.endswith('.py'))]:
                return True
    if py and re.search(r'TestLoader\.discover\(|\bunittest\.main\(\s*module\s*=\s*None', m):   # koşturucu betik (bütçe: run_tests.py)
        return True
    if py and re.search(r'unittest\s+discover', m):
        s = re.search(r'unittest\s+discover(?:\s+-s\s+([\w./-]+))?', m)
        if not s.group(1) or goreli.startswith(s.group(1).strip('./') + '/'):
            return True
    return False


# ---------- depo okuyucular
class Depo:
    def __init__(self, dosyalar, oku, ara=None):
        self.dosyalar, self._oku, self._ara = dosyalar, oku, ara or (lambda d: [f for f in dosyalar if d in self.oku(f)])
        self._ci = None
        self._ekran = None

    def veri_kapsami(self, yol):
        """Test verisi (soru kümesi .json gibi) onu okuyan test CI'da koşuyorsa korunur."""
        if yol.endswith(('.json', '.csv', '.txt')):
            return any(f != yol and TESTVARI.search(f) and kapsaniyor(f, self.ci()) for f in self._ara(posixpath.basename(yol)))
        return False

    def ekran_kapsami(self):
        """ekran.json'u ortak ekran testiyle koşturan ve kendisi CI'da koşan sarmalayıcı test var mı (Emanet: tests/test_ekran.py)?"""
        if self._ekran is None:
            sarmal = [f for f in self._ara('ekran_testleri') if TESTVARI.search(f) and not f.endswith(('ekran_testleri.py', '.json', '.md'))]
            self._ekran = any(kapsaniyor(f, self.ci()) for f in sarmal)
        return self._ekran

    def oku(self, f):
        try:
            return self._oku(f)
        except Exception:   # okunamayan dosya boş sayılır
            return ''

    def bul(self, yol):
        if yol in self.dosyalar:
            return yol
        son = [f for f in self.dosyalar if f.endswith('/' + yol)]
        return son[0] if len(son) == 1 else None

    def ci(self):
        if self._ci is None:
            self._ci = ci_metinleri(self.dosyalar, self.oku)
        return self._ci


def git(*a, cwd=None):
    return subprocess.run(['git', *a], cwd=cwd, capture_output=True, text=True, check=True, timeout=300).stdout


def git_ara(klasor, ref, desen):
    r = subprocess.run(['git', 'grep', '-l', '-F', desen, *([ref] if ref else []), '--'], cwd=klasor, capture_output=True, text=True, timeout=120)
    return [x.split(':', 1)[1] if ref else x for x in r.stdout.splitlines()]


def bu_depo():
    dosyalar = set(git('ls-files', cwd=KOK).splitlines())
    return Depo(dosyalar, lambda f: open(os.path.join(KOK, f), encoding='utf-8', errors='ignore').read(), lambda d: git_ara(KOK, None, d))


def git_depo(klasor, ref):
    dosyalar = set(git('ls-tree', '-r', '--name-only', ref, cwd=klasor).splitlines())
    return Depo(dosyalar, lambda f: git('show', f'{ref}:{f}', cwd=klasor), lambda d: git_ara(klasor, ref, d))


def depo_getir(ad, yerel=None, gecici=None):
    """[Depo]: ana dal; iki dallı depoda (Kesit SQL, Python, Power BI) testler kaynak dalında koştuğu için o da."""
    if ad == 'ysfdurak.com':
        return [bu_depo()]
    if yerel:
        k = os.path.join(yerel, ad)
        if not os.path.exists(os.path.join(k, '.git')):
            return []
        dallar = [r for r in ('origin/main', 'origin/kaynak') if subprocess.run(['git', 'rev-parse', '-q', '--verify', r], cwd=k, capture_output=True).returncode == 0]
        return [git_depo(k, r) for r in dallar]
    sonuc = []
    for dal in ('main', 'kaynak'):
        d = tek_klon(ad, dal, os.path.join(gecici, f'{ad}@{dal}'))
        if d:
            sonuc.append(d)
    return sonuc


def tek_klon(ad, dal, hedef):
    token = os.environ.get('GITHUB_TOKEN', '')
    adres = f'https://x-access-token:{token}@github.com/{SAHIP}/{ad}.git' if token else f'https://github.com/{SAHIP}/{ad}.git'
    try:
        subprocess.run(['git', 'clone', '-q', '--depth', '1', '--filter=blob:limit=300k', '--no-checkout', '--branch', dal, adres, hedef],
                       capture_output=True, check=True, timeout=300, env={**os.environ, 'GIT_TERMINAL_PROMPT': '0'})
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return None
    return git_depo(hedef, 'HEAD')


# ---------- PR durumu
def api(yol):
    if os.environ.get('GH_CLI'):
        r = subprocess.run(['gh', 'api', yol], capture_output=True, text=True, timeout=60)
        return json.loads(r.stdout) if r.returncode == 0 else {'_yok': True} if 'Not Found' in r.stdout + r.stderr else None
    istek = urllib.request.Request('https://api.github.com' + yol, headers={'accept': 'application/vnd.github+json', 'user-agent': 'hata-defteri-kontrol',
                                   **({'authorization': 'Bearer ' + os.environ['GITHUB_TOKEN']} if os.environ.get('GITHUB_TOKEN') else {})})
    try:
        with urllib.request.urlopen(istek, timeout=30) as y:
            return json.load(y)
    except urllib.error.HTTPError as e:
        return {'_yok': True} if e.code == 404 else None
    except (urllib.error.URLError, ValueError, TimeoutError):
        return None


def duzeltme_atiflari(duzeltme, proje, depolar):
    """Düzeltme satırındaki PR ve dal atıfları: [(depo, 'pr', no) | (depo, 'dal', ad)]."""
    if YAPILMADI.search(duzeltme):
        return []
    tek = [x for x in dict.fromkeys(depo_adi(p, depolar) for p in proje) if x]
    sonuc = []
    for d, n in re.findall(r'github\.com/ysfdurak/([\w.-]+)/pull/(\d+)', duzeltme):
        sonuc.append((d, 'pr', int(n)))
    temiz = re.sub(r'https?://\S+', '', duzeltme)
    for d, n in re.findall(r'(?<![\w/])([\w.-]+)#(\d+)\b', temiz):
        dd = depo_adi(d, depolar)
        if dd:
            sonuc.append((dd, 'pr', int(n)))
    def adli(m):   # "kesit-istatistik PR #44", "kesit-powerbi PR #95 ve #96": numara satırdaki depoya aittir, kaydın projesine değil
        ad = m.group(1).replace('İ', 'i').lower()
        dd = depo_adi(m.group(1), depolar) or next((x for x in depolar if x.lower() == ad), None) or depo_adi(KISA.get(ad, ''), depolar)
        if not dd:
            return m.group(0)
        sonuc.extend((dd, 'pr', int(n)) for n in re.findall(r'#(\d+)', m.group(2)))
        return ''
    kisa = '|'.join(sorted(map(re.escape, KISA), key=len, reverse=True))
    temiz2 = re.sub(rf'(?<![\w/.-])((?i:{kisa})|[\w.-]+)\s+(?:PR)?((?:\s*(?:,|ve)?\s*#\d+\b)+)', adli, re.sub(r'[\w.-]+#\d+', '', temiz))
    for n in re.findall(r'(?:\bPR\s*|(?<![\w.#-]))#(\d+)\b', temiz2):
        if len(tek) == 1:
            sonuc.append((tek[0], 'pr', int(n)))
    for d, dal in re.findall(r'\(([\w.-]+),\s*dal\s+([\w./-]+[\w-])\)', temiz):
        dd = depo_adi(d, depolar)
        if dd:
            sonuc.append((dd, 'dal', dal))
    return list(dict.fromkeys(sonuc))


# Sürüm düzeni (24 Aralık 2026): acil olmayan düzeltme projenin tek taslak "Sıradaki sürüm" PR'ında birikir. Defter kaydı o
# PR'ı gösterince düzeltme bilerek bekliyordur: 'sirada' kırmızı sayılmaz. PR birleşmeden kapanırsa 'kapandi' yine kırmızı.
# 25 Aralık 2026: Emanet kaydı emanet#102'yi gösterdiği için ortak şablon PR'ı (#693) defter-depolar'da takıldı.
SIRADAKI = 'Sıradaki sürüm'


def _acik_durum(taslak, baslik):
    return 'sirada' if taslak and (baslik or '').strip().startswith(SIRADAKI) else 'acik'


def atif_durumu(depo, tur, deger, onbellek):
    """'birlesti' | 'acik' | 'sirada' (taslak Sıradaki sürüm PR'ı) | 'kapandi' | None (bakılamadı)."""
    k = (depo, tur, deger)
    if k not in onbellek:
        if tur == 'pr':
            v = api(f'/repos/{SAHIP}/{depo}/pulls/{deger}')
            onbellek[k] = None if not v else 'pr-degil' if v.get('_yok') else 'birlesti' if v.get('merged_at') else _acik_durum(v.get('draft'), v.get('title')) if v.get('state') == 'open' else 'kapandi'
        else:
            v = api(f'/repos/{SAHIP}/{depo}/pulls?head={SAHIP}:{deger}&state=all&per_page=20')
            if v is None or isinstance(v, dict) or not v:   # o adla PR yok (dal başka adla gönderilmiş olabilir): bakılamadı
                onbellek[k] = None
            elif any(p.get('merged_at') for p in v):
                onbellek[k] = 'birlesti'
            else:
                acik = [p for p in v if p.get('state') == 'open']
                onbellek[k] = (_acik_durum(acik[0].get('draft'), acik[0].get('title')) if acik else 'kapandi')
    return onbellek[k]


def onden_doldur(atiflar, onbellek, sorgula=None):
    """PR durumlarını tek GraphQL sorgusuyla (100'erli) alır. Neden (23 Aralık 2026): her PR için ayrı istek koşu başına 179
    istekti; saatte 9 koşu deponun 1000 isteklik sınırını doldurdu, CodeQL işleri "API rate limit" ile kırmızıya döndü.
    Sorgu başarısızsa önbellek boş kalır, atif_durumu tek tek sorar."""
    pr = sorted({(d, n) for d, tur, n in atiflar if tur == 'pr'})
    for i in range(0, len(pr), 100):
        dilim = pr[i:i + 100]
        govde = ' '.join(f'a{j}: repository(owner: "{SAHIP}", name: "{d}") {{ pullRequest(number: {n}) {{ state isDraft title }} }}' for j, (d, n) in enumerate(dilim))
        veri = ((sorgula or graphql)('{ ' + govde + ' }') or {}).get('data')
        if not veri:
            return
        for j, (d, n) in enumerate(dilim):
            depo = veri.get(f'a{j}')
            pr_ = (depo or {}).get('pullRequest') or {}
            durum = pr_.get('state')
            if durum == 'OPEN':
                onbellek[(d, 'pr', n)] = _acik_durum(pr_.get('isDraft'), pr_.get('title'))
                continue
            onbellek[(d, 'pr', n)] = None if depo is None else {'MERGED': 'birlesti', 'CLOSED': 'kapandi'}.get(durum, 'pr-degil')


def graphql(sorgu):
    if not os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_CLI'):
        return None
    istek = urllib.request.Request('https://api.github.com/graphql', data=json.dumps({'query': sorgu}).encode(), headers={
        'content-type': 'application/json', 'user-agent': 'hata-defteri-kontrol', 'authorization': 'Bearer ' + os.environ['GITHUB_TOKEN']})
    try:
        with urllib.request.urlopen(istek, timeout=60) as y:
            return json.load(y)
    except (urllib.error.URLError, ValueError, TimeoutError):
        return None


# ---------- Türdeş kanıtı
def kanit_denetle(metin, depolar, bugun, sorgula=None):
    """Türdeş satırındaki depo@commit o depoda gerçekten var mı: (aykırılıklar, bakılamayan depolar, bakılan sayısı).
    Tek GraphQL sorgusuyla (100'erli) ve yalnız son 14 günün kayıtlarında: API sınırı kayıt sayısıyla büyümesin."""
    istenen = []
    for parca in re.split(r'\n### ', metin)[1:]:
        t = re.search(r'tarih=(\d{4}-\d{2}-\d{2})', parca)
        s = re.search(r'^\*\*Türdeş:\*\*(.*)$', parca, re.M)
        if t and s and (bugun - datetime.date.fromisoformat(t.group(1))).days <= 14:
            istenen += [(parca.split('\n', 1)[0].strip(), d, n) for d, n in re.findall(r'(?<![\w.-])([\w.-]+)@([0-9a-f]{7,40})\b', s.group(1)) if d in depolar]
    ayk, bakilamadi, bakilan = [], set(), 0
    for i in range(0, len(istenen), 100):
        dilim = istenen[i:i + 100]
        govde = ' '.join(f'a{j}: repository(owner: "{SAHIP}", name: "{d}") {{ object(expression: "{n}") {{ __typename }} }}' for j, (_, d, n) in enumerate(dilim))
        veri = ((sorgula or graphql)('{ ' + govde + ' }') or {}).get('data') or {}
        for j, (baslik, d, n) in enumerate(dilim):
            depo = veri.get(f'a{j}')
            if depo is None:   # gizli depo ya da ağ yok
                bakilamadi.add(d)
                continue
            bakilan += 1
            if (depo.get('object') or {}).get('__typename') != 'Commit':
                ayk.append((anahtar('turdes-kanit', baslik, f'{d}@{n}'), f'{baslik}: Türdeş satırındaki commit o depoda yok: {d}@{n}'))
    return ayk, bakilamadi, bakilan


# ---------- denetim
def denetle(metin, depolar, getir, durum):
    """(aykırılıklar [(anahtar, ileti)], bakılamayan sayısı, bakılan sayısı). getir(depo) → Depo|None, durum(depo, tür, değer)."""
    ayk, bakilamadi, bakilan, onbellek = [], set(), 0, {}

    def depo(ad):   # [Depo]: ana dal, iki dallı depoda kaynak dalı da; okunamazsa []
        if ad not in onbellek:
            onbellek[ad] = getir(ad) or []
        return onbellek[ad]

    for baslik, proje, koruma, duzeltme in kayitlar(metin):
        # Düzeltmesi taslak "Sıradaki sürüm" PR'ında bekleyen kaydın koruyan testi de o PR'dadır: ana dalda yokluğu aykırılık
        # değil, bekleyiştir (26 Aralık 2026: "sırada" yalnız düzeltme satırında tanınıyordu; koruma satırı aynı kaydı kırmızı
        # yapıyor, sıradaki sürüme giren her düzeltmenin defter kaydı PR'ını durduruyordu). PR birleşince dosya aranır.
        sirada = {d for d, tur, deger in duzeltme_atiflari(duzeltme, proje, depolar) if durum(d, tur, deger) == 'sirada'}
        for aday, yol in koruma_yollari(koruma, proje, depolar):
            okunan = [(a, x) for a in aday for x in depo(a)]
            okunamayan = [a for a in aday if not depo(a)]
            bulunan = [(a, d, d.bul(yol)) for a, d in okunan if d.bul(yol)]
            if not bulunan and okunamayan:   # test okunamayan depoda olabilir
                bakilamadi.update(okunamayan)
                continue
            if not bulunan and sirada & set(aday):   # test o deponun Sıradaki sürüm PR'ıyla gelecek
                continue
            bakilan += 1
            if not bulunan:
                ayk.append((anahtar('koruma-yok', baslik, yol), f'{baslik}: korumadaki test ana dalda yok: {"/".join(aday)} › {yol}'))
            elif not any(kapsaniyor(tam, d.ci()) or tam.endswith('ekran.json') and d.ekran_kapsami() or d.veri_kapsami(tam) for _, d, tam in bulunan):
                a, _, tam = bulunan[0]
                ayk.append((anahtar('koruma-ci', baslik, yol), f'{baslik}: korumadaki test hiçbir CI işinde koşmuyor: {a} › {tam}'))
        for d, tur, deger in duzeltme_atiflari(duzeltme, proje, depolar):
            s = durum(d, tur, deger)
            if s is None:
                bakilamadi.add(d)
                continue
            if s in ('pr-degil', 'sirada'):   # "#1563" gibi çağrı no; ya da düzeltme Sıradaki sürüm PR'ında bilerek bekliyor
                continue
            bakilan += 1
            if s != 'birlesti':
                ad = f'{d}#{deger}' if tur == 'pr' else f'{d} dalı {deger}'
                ayk.append((anahtar('duzeltme', baslik, f'{d}|{deger}'), f'{baslik}: düzeltme ana dalda değil ({ad} {"açık" if s == "acik" else "birleşmeden kapandı"})'))
    return ayk, sorted(bakilamadi), bakilan


def calistir(metin, yerel=None, taban_yaz=False):
    with open(os.path.join(KOK, 'araclar', 'portfoy', 'envanter.json'), encoding='utf-8') as f:
        depolar = set(json.load(f)['depolar'])
    pr_durum = {}
    onden_doldur([x for _, p, _, d in kayitlar(metin) for x in duzeltme_atiflari(d, p, depolar)], pr_durum)
    print(f'PR durumu toplu alındı: {len(pr_durum)}')
    with tempfile.TemporaryDirectory() as gecici:
        ayk, bakilamadi, bakilan = denetle(metin, depolar, lambda a: depo_getir(a, yerel, gecici), lambda *a: atif_durumu(*a, pr_durum))
    k_ayk, k_yok, k_bakilan = kanit_denetle(metin, depolar, datetime.date.today())
    print(f'Türdeş kanıtı: {k_bakilan} commit soruldu, {len(k_ayk)} tanesi o depoda yok')
    ayk, bakilamadi, bakilan = ayk + k_ayk, sorted(set(bakilamadi) | k_yok), bakilan + k_bakilan
    anahtarlar = sorted({a for a, _ in ayk})
    if taban_yaz:
        eski = set(json.load(open(TABAN, encoding='utf-8'))['kayitlar']) if os.path.exists(TABAN) else None
        if eski is not None and not set(anahtarlar) <= eski:
            return [f'Taban yalnız küçülür; yeni aykırılık tabana eklenmez: {i}' for a, i in ayk if a not in eski], bakilamadi, bakilan, 0, []
        with open(TABAN, 'w', encoding='utf-8') as f:
            json.dump({'_aciklama': 'tools/hata_defteri_canli.py tabanı: 19.12.2026 itibarıyla koruması CI\'da koşmayan ya da düzeltmesi '
                       'ana dala girmemiş kayıtlar (tür:özet). Yalnız küçülür; ayrıntılı liste: python3 tools/hata-defteri-kontrol.py --canli --hepsi.',
                       'kayitlar': anahtarlar}, f, ensure_ascii=False, indent=1)
        return [], bakilamadi, bakilan, len(anahtarlar), [i for _, i in ayk]
    taban = set(json.load(open(TABAN, encoding='utf-8'))['kayitlar']) if os.path.exists(TABAN) else set()
    yeni = [i for a, i in ayk if a not in taban]
    return yeni, bakilamadi, bakilan, len(taban & set(anahtarlar)), [i for a, i in ayk if a in taban]
