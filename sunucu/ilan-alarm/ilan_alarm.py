#!/usr/bin/env python3
"""İlan alarmı: Upwork'te kurallarımıza uyan yeni bir ilan çıkınca telefona (ntfy) haber verir.
Sunucuda /usr/local/bin/ysf-ilan-alarm olarak durur; cron 10 dakikada bir çalıştırır (kurulum-ilan-alarm.sh).

Neden (1 Ocak 2027): içeriği uyan ilanlar ilk 1-3 saatte 20-50 teklif alıyordu; günde bir tarama geç kalıyordu.
Yalnız resmî Upwork API'siyle (GraphQL, OAuth 2.0) ilan OKUR. Teklif göndermez, mesaj atmaz, hesapta işlem yapmaz:
Upwork otomatik teklif göndermeyi yasaklar ve her ilanı kullanıcı kendisi inceleyip elle başvurur.

Upwork API şartları gereği ilan içeriği üçüncü tarafa aktarılmaz: süzme sabit kurallarla burada yapılır (yapay zekâ
yok), bildirime yalnız başlık, puan, teklif sayısı, ücret ve bağlantı yazılır; ilan metni yazılmaz.

  ysf-ilan-alarm              → yeni ilanları çek, süz, uyanları bildir (cron bunu çağırır)
  ysf-ilan-alarm yetki        → bir kerelik Upwork izni (bağlantıyı aç, dönen adresteki code'u yapıştır)
  ysf-ilan-alarm dene         → telefona deneme bildirimi
  ysf-ilan-alarm durum        → son çalışma, bildirilen ilanlar, anahtarın süresi
  ysf-ilan-alarm kuru         → API'den çek ve puanla ama bildirme, hatırlama (kuralları ayarlarken)
"""
import datetime as dt
import getpass
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

KOK = os.environ.get('ILAN_KOK', '/var/lib/ysf-ilan-alarm')
ORTAM = os.environ.get('ILAN_ORTAM', '/etc/ysf-ilan-alarm.env')
YETKI_URL = 'https://www.upwork.com/ab/account-security/oauth2/authorize'
TOKEN_URL = os.environ.get('ILAN_TOKEN_URL', 'https://www.upwork.com/api/v3/oauth2/token')
GRAPHQL_URL = os.environ.get('ILAN_GRAPHQL_URL', 'https://api.upwork.com/graphql')
HATIRLA_GUN = 14
ZAMAN_ASIMI = 20

# Arama kelimeleri: her biri ayrı sorgu (en yeni 50 ilan). Sunucuda ILAN_ARAMALAR="a|b|c" ile değiştirilebilir.
ARAMALAR = ['power bi', 'excel dashboard', 'excel automation', 'power query', 'google sheets automation',
            'warehouse', 'inventory', 'production planning']

# --- Kurallar (Upwork ilan notları dokümanı ve sabah taramasıyla aynı) ---
TEKLIF_SINIRI = 15          # bu sayının üstünde teklif varsa geç
EN_ESKI_SAAT = 24           # daha eski ilan bildirilmez
SAATLIK_EN_AZ = 15          # saatlik üst sınırı bunun altındaysa geç
SABIT_EN_AZ = 50            # sabit bütçe bunun altındaysa geç
HARCAMA_ISE_ALIM_EN_AZ = 100  # toplam harcama / işe alım
BILDIRIM_ESIGI = 40         # uyum puanı bunun altındaysa bildirilmez
YUKSEK_ONCELIK = 70

# Metinde geçerse geç (ilan başlığı + açıklaması; küçük harf).
YASAK = [
    (r'\bno ai\b|without (using )?ai|ai[- ]generated (proposals?|content) (will be|are) (rejected|ignored)', '"No AI" şartı'),
    (r'\b(zoom|google meet|teams) (call|meeting)|video call|phone call|voice call|on a call|daily (standup|stand-up|call)|screen ?record|loom video|screen share', 'görüşme, video ya da ekran kaydı'),
    (r'\bdata entry\b|copy[ &-]+paste|lead (list|generation)|\bscrap(e|ing)\b|cold call', 'alan dışı (veri girişi, lead, scraping)'),
    (r'virtual assistant|executive assistant|\bcoordinator\b|customer support|sales (rep|representative)|appointment setter', 'asistan, koordinatör ya da satış rolü'),
    (r'native (german|french|spanish|dutch|italian|arabic|japanese|portuguese)|fluent in (german|french|spanish|dutch|italian|japanese|portuguese)', 'İngilizce dışında dil'),
    (r'database migration|\bdba\b|database administrat', 'DBA ya da taşıma işi'),
]

# Uyum puanı: metinde geçen her kalıp puan ekler (en çok 100).
ANAHTAR = [
    (r'power ?bi', 30), (r'\bdax\b', 10), (r'power query', 15), (r'\bexcel\b', 20), (r'\bvba\b|macro', 10),
    (r'google sheets|apps script', 15), (r'dashboard', 15), (r'\bkpi', 10), (r'report(ing)? automation|automate (the |our )?report', 15),
    (r'warehouse|\bwms\b', 25), (r'inventory|stock (level|control|management)', 20), (r'logistics|supply chain|fulfil?ment', 15),
    (r'production planning|capacity planning|workforce planning|staffing', 20), (r'\blean\b|process improvement|kaizen', 15),
    (r'\bsql\b', 5), (r'\bpython\b|pandas', 5), (r'data cleaning|data validation|reconcil', 10),
]


def simdi():
    return dt.datetime.now(dt.timezone.utc)


def ortam_dosyasi(yol=ORTAM):
    """KEY=deger satırlarını os.environ'a ekler; zaten tanımlı olanı ezmez."""
    try:
        with open(yol, encoding='utf-8') as f:
            for s in f.read().splitlines():
                s = s.strip()
                if not s or s.startswith('#') or '=' not in s:
                    continue
                k, v = s.split('=', 1)
                os.environ.setdefault(k.strip(), v.strip())
    except FileNotFoundError:
        pass


def oku_json(ad, varsayilan):
    try:
        with open(os.path.join(KOK, ad), encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return varsayilan


def yaz_json(ad, veri):
    os.makedirs(KOK, mode=0o700, exist_ok=True)
    yol = os.path.join(KOK, ad)
    gecici = yol + '.tmp'
    fd = os.open(gecici, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        json.dump(veri, f, ensure_ascii=False, indent=1)
    os.replace(gecici, yol)


def http(url, veri=None, basliklar=None, form=False):
    """JSON döner; hata gövdesini mesaja ekler (anahtar ya da token yazmaz)."""
    basliklar = dict(basliklar or {})
    govde = None
    if veri is not None:
        if form:
            govde = urllib.parse.urlencode(veri).encode()
            basliklar['Content-Type'] = 'application/x-www-form-urlencoded'
        else:
            govde = json.dumps(veri).encode()
            basliklar['Content-Type'] = 'application/json'
    basliklar.setdefault('Accept', 'application/json')
    istek = urllib.request.Request(url, data=govde, headers=basliklar, method='POST' if govde is not None else 'GET')
    try:
        with urllib.request.urlopen(istek, timeout=ZAMAN_ASIMI) as r:
            return json.loads(r.read().decode() or '{}')
    except urllib.error.HTTPError as e:
        metin = e.read().decode(errors='replace')[:300]
        raise RuntimeError(f'HTTP {e.code} {url.split("?")[0]}: {metin}') from None


# --- ntfy ---

def bildir(baslik, mesaj, oncelik=3, tikla=None, etiketler=None, gonder=None):
    """ntfy'a JSON ile gönderir (Türkçe harfler HTTP başlığında bozuluyordu; JSON sunucu köküne gider)."""
    url = os.environ.get('ILAN_NTFY_URL', '')
    if not url.startswith('https://'):
        print(f'BİLDİRİM (adres yok): {baslik} — {mesaj}', file=sys.stderr)
        return False
    kok, konu = url.rstrip('/').rsplit('/', 1)
    veri = {'topic': konu, 'title': baslik[:200], 'message': mesaj[:1000], 'priority': oncelik,
            'tags': etiketler or ['briefcase']}
    if tikla:
        veri['click'] = tikla
    (gonder or http)(kok, veri)
    return True


# --- OAuth ---

def yetki_adresi():
    q = {'response_type': 'code', 'client_id': os.environ['ILAN_CLIENT_ID'], 'redirect_uri': os.environ['ILAN_REDIRECT_URI']}
    return YETKI_URL + '?' + urllib.parse.urlencode(q)


def kod_ayikla(girdi):
    """Kullanıcı ya yalnız code'u ya da tarayıcıdaki adresin tamamını yapıştırabilir."""
    girdi = girdi.strip()
    if '://' in girdi or girdi.startswith('?') or 'code=' in girdi:
        q = urllib.parse.parse_qs(urllib.parse.urlsplit(girdi).query or girdi.lstrip('?'))
        return (q.get('code') or [''])[0]
    return girdi


def token_kaydet(cevap):
    if 'access_token' not in cevap:
        raise RuntimeError('Upwork token vermedi: ' + ', '.join(k for k in cevap if k not in ('refresh_token',)))
    t = {'access_token': cevap['access_token'], 'refresh_token': cevap.get('refresh_token', ''),
         'bitis': (simdi() + dt.timedelta(seconds=int(cevap.get('expires_in', 86400)) - 300)).isoformat(),
         'yenileme': simdi().isoformat()}
    yaz_json('token.json', t)
    return t


def token_al(kod, istek=http):
    return token_kaydet(istek(TOKEN_URL, {'grant_type': 'authorization_code', 'client_id': os.environ['ILAN_CLIENT_ID'],
                                          'client_secret': os.environ['ILAN_CLIENT_SECRET'], 'code': kod,
                                          'redirect_uri': os.environ['ILAN_REDIRECT_URI']}, form=True))


def gecerli_token(istek=http, an=None):
    t = oku_json('token.json', None)
    if not t:
        raise YetkiYok('Henüz Upwork izni verilmedi')
    if dt.datetime.fromisoformat(t['bitis']) > (an or simdi()):
        return t['access_token']
    try:
        cevap = istek(TOKEN_URL, {'grant_type': 'refresh_token', 'client_id': os.environ['ILAN_CLIENT_ID'],
                                  'client_secret': os.environ['ILAN_CLIENT_SECRET'], 'refresh_token': t['refresh_token']}, form=True)
    except RuntimeError as e:
        raise YetkiYok(f'Token yenilenemedi ({str(e)[:80]})') from None
    return token_kaydet(cevap)['access_token']


class YetkiYok(Exception):
    pass


# --- Upwork arama ---

SORGU = '''query ara($filtre: MarketplaceJobPostingsSearchFilter, $tur: MarketplaceJobPostingSearchType, $sira: [MarketplaceJobPostingSearchSortAttribute]) {
  marketplaceJobPostingsSearch(marketPlaceJobFilter: $filtre, searchType: $tur, sortAttributes: $sira) {
    edges { node {
      id title description ciphertext createdDateTime publishedDateTime
      experienceLevel engagement duration totalApplicants
      amount { rawValue } hourlyBudgetMin { rawValue } hourlyBudgetMax { rawValue }
      client { totalSpent { rawValue } totalHires verificationStatus }
    } }
  }
}'''


def ara(kelime, token, istek=http):
    """Kısmi GraphQL hatalarında (ör. bazı ilanlarda amount null) gelen veriyi yine kullanır."""
    basliklar = {'Authorization': f'Bearer {token}'}
    if os.environ.get('ILAN_TENANT_ID'):
        basliklar['X-Upwork-API-TenantId'] = os.environ['ILAN_TENANT_ID']
    cevap = istek(GRAPHQL_URL, {'query': SORGU, 'variables': {
        'filtre': {'searchExpression_eq': kelime, 'pagination_eq': {'first': 50, 'after': '0'}},
        'tur': 'USER_JOBS_SEARCH', 'sira': [{'field': 'RECENCY'}]}}, basliklar)
    veri = ((cevap.get('data') or {}).get('marketplaceJobPostingsSearch') or {}).get('edges') or []
    if not veri and cevap.get('errors'):
        raise RuntimeError('GraphQL: ' + '; '.join(str(h.get('message', ''))[:120] for h in cevap['errors'][:3]))
    return [k['node'] for k in veri if k and k.get('node')]


# --- Değerlendirme ---

def sayi(d, *yol):
    for a in yol:
        if not isinstance(d, dict):
            return None
        d = d.get(a)
    try:
        return float(d) if d is not None and d != '' else None
    except (TypeError, ValueError):
        return None


def zaman(ilan):
    for alan in ('publishedDateTime', 'createdDateTime'):
        s = ilan.get(alan)
        if s:
            try:
                return dt.datetime.fromisoformat(str(s).replace('Z', '+00:00'))
            except ValueError:
                pass
    return None


def degerlendir(ilan, an=None):
    """(bildir_mi, puan, neden) döner. Neden, bildirilmeyen ilan için elenme sebebidir."""
    an = an or simdi()
    metin = f"{ilan.get('title') or ''}\n{ilan.get('description') or ''}".lower()
    z = zaman(ilan)
    if z and an - z > dt.timedelta(hours=EN_ESKI_SAAT):
        return False, 0, 'eski'
    teklif = sayi(ilan, 'totalApplicants')
    if teklif is not None and teklif > TEKLIF_SINIRI:
        return False, 0, f'{int(teklif)} teklif'
    if str(ilan.get('experienceLevel') or '').upper() == 'EXPERT':
        return False, 0, 'Expert seviye'
    if re.search(r'30\+|more than 30|full[ _-]?time', str(ilan.get('engagement') or '').lower()):
        return False, 0, 'haftada 30 saatten fazla'
    saatlik_ust = sayi(ilan, 'hourlyBudgetMax', 'rawValue')
    sabit = sayi(ilan, 'amount', 'rawValue')
    if saatlik_ust and saatlik_ust < SAATLIK_EN_AZ:
        return False, 0, f'saatlik en çok ${saatlik_ust:g}'
    if not saatlik_ust and sabit and sabit < SABIT_EN_AZ:
        return False, 0, f'sabit ${sabit:g}'
    musteri = ilan.get('client') or {}
    durum = str(musteri.get('verificationStatus') or '').upper()
    if durum and 'VERIFIED' not in durum.replace('UNVERIFIED', ''):
        return False, 0, 'ödeme doğrulanmamış'
    harcama, alim = sayi(musteri, 'totalSpent', 'rawValue'), sayi(musteri, 'totalHires')
    if harcama is not None and alim and harcama / alim < HARCAMA_ISE_ALIM_EN_AZ:
        return False, 0, 'işe alım başına harcama düşük'
    for kalip, neden in YASAK:
        if re.search(kalip, metin):
            return False, 0, neden
    puan = min(100, sum(p for kalip, p in ANAHTAR if re.search(kalip, metin)))
    if puan < BILDIRIM_ESIGI:
        return False, puan, f'uyum %{puan}'
    return True, puan, ''


def ozet(ilan, puan, an=None):
    an = an or simdi()
    parca = []
    teklif = sayi(ilan, 'totalApplicants')
    parca.append(f'{int(teklif)} teklif' if teklif is not None else 'teklif sayısı ?')
    alt, ust = sayi(ilan, 'hourlyBudgetMin', 'rawValue'), sayi(ilan, 'hourlyBudgetMax', 'rawValue')
    sabit = sayi(ilan, 'amount', 'rawValue')
    if ust:
        parca.append(f'${alt or 0:g}–{ust:g}/sa')
    elif sabit:
        parca.append(f'sabit ${sabit:g}')
    z = zaman(ilan)
    if z:
        dk = max(0, int((an - z).total_seconds() // 60))
        parca.append(f'{dk} dk önce' if dk < 60 else f'{dk // 60} sa önce')
    harcama = sayi(ilan.get('client') or {}, 'totalSpent', 'rawValue')
    if harcama:
        parca.append(f'müşteri ${harcama / 1000:.1f}k harcamış' if harcama >= 1000 else f'müşteri ${harcama:g} harcamış')
    return ' · '.join(parca)


def ilan_adresi(ilan):
    c = ilan.get('ciphertext') or ''
    return f'https://www.upwork.com/jobs/{c}' if c else 'https://www.upwork.com/nx/find-work/'


# --- Komutlar ---

def calis(istek=http, gonder=None, kuru=False, an=None):
    an = an or simdi()
    durum = oku_json('durum.json', {})
    gorulen = oku_json('gorulen.json', {})
    try:
        token = gecerli_token(istek, an)
    except YetkiYok as e:
        son = durum.get('yetki_uyarisi', '')
        if not son or an - dt.datetime.fromisoformat(son) > dt.timedelta(hours=24):
            bildir('İlan alarmı: Upwork izni gerekli', f'{e}. Sunucuda: sudo ysf-ilan-alarm yetki', 4, etiketler=['warning'], gonder=gonder)
            durum['yetki_uyarisi'] = an.isoformat()
            yaz_json('durum.json', durum)
        print(f'YETKİ: {e}', file=sys.stderr)
        return 2
    aramalar = [a.strip() for a in os.environ.get('ILAN_ARAMALAR', '|'.join(ARAMALAR)).split('|') if a.strip()]
    yeni, hata, bildirilen = {}, [], []
    for kelime in aramalar:
        try:
            for ilan in ara(kelime, token, istek):
                if ilan.get('id') and ilan['id'] not in gorulen:
                    yeni.setdefault(ilan['id'], ilan)
        except RuntimeError as e:
            hata.append(f'{kelime}: {e}')
    for iid, ilan in yeni.items():
        uy, puan, neden = degerlendir(ilan, an)
        if kuru:
            print(f"{'BİLDİR' if uy else 'geç  '} %{puan:>3} {(ilan.get('title') or '')[:70]}  {neden}")
            continue
        gorulen[iid] = an.isoformat()
        if uy:
            bildir(f"%{puan} · {ilan.get('title') or 'Yeni ilan'}", ozet(ilan, puan, an),
                   5 if puan >= YUKSEK_ONCELIK else 4, tikla=ilan_adresi(ilan), gonder=gonder)
            bildirilen.append({'zaman': an.isoformat(), 'puan': puan, 'baslik': (ilan.get('title') or '')[:120]})
    if kuru:
        return 0
    sinir = an - dt.timedelta(days=HATIRLA_GUN)
    gorulen = {k: v for k, v in gorulen.items() if dt.datetime.fromisoformat(v) > sinir}
    yaz_json('gorulen.json', gorulen)
    durum.update({'son_calisma': an.isoformat(), 'yeni': len(yeni), 'bildirilen': len(bildirilen), 'hata': hata[:5]})
    durum['son_bildirilenler'] = (bildirilen + durum.get('son_bildirilenler', []))[:20]
    durum.pop('yetki_uyarisi', None)
    if hata and len(hata) == len(aramalar):
        son = durum.get('hata_uyarisi', '')
        if not son or an - dt.datetime.fromisoformat(son) > dt.timedelta(hours=24):
            bildir('İlan alarmı: arama çalışmıyor', hata[0][:300], 4, etiketler=['warning'], gonder=gonder)
            durum['hata_uyarisi'] = an.isoformat()
    yaz_json('durum.json', durum)
    for h in hata:
        print('HATA', h, file=sys.stderr)
    return 1 if hata and len(hata) == len(aramalar) else 0


def yetki(istek=http, girdi=None):
    print('1) Bu bağlantıyı kendi tarayıcında aç, Upwork hesabınla izin ver:\n')
    print('   ' + yetki_adresi() + '\n')
    print('2) Upwork seni geri dönüş adresine gönderecek (sayfa açılmayabilir, sorun değil).')
    print('   Tarayıcının adres çubuğundaki adresin TAMAMINI kopyala ve buraya yapıştır (ekranda görünmez):')
    kod = kod_ayikla(girdi if girdi is not None else getpass.getpass('   Adres: '))
    if not kod:
        print('Adreste code= bulunamadı; hiçbir şey yazılmadı.', file=sys.stderr)
        return 1
    token_al(kod, istek)
    print('İzin kaydedildi. Deneme araması yapılıyor...')
    ilanlar = ara(ARAMALAR[0], gecerli_token(istek), istek)
    print(f'Tamam: "{ARAMALAR[0]}" için {len(ilanlar)} ilan okundu.')
    return 0


def goster_durum():
    d, t = oku_json('durum.json', {}), oku_json('token.json', {})
    print('Son çalışma :', d.get('son_calisma', '-'), '| yeni:', d.get('yeni', '-'), '| bildirilen:', d.get('bildirilen', '-'))
    print('Token       :', 'var, yenileme ' + t.get('yenileme', '?')[:16] if t else 'YOK (sudo ysf-ilan-alarm yetki)')
    for h in d.get('hata', []):
        print('Hata        :', h)
    for b in d.get('son_bildirilenler', [])[:10]:
        print(f"  {b['zaman'][:16]}  %{b['puan']:>3}  {b['baslik']}")
    return 0


def main(argv):
    ortam_dosyasi()
    komut = argv[1] if len(argv) > 1 else ''
    if komut == 'yetki':
        return yetki()
    if komut == 'dene':
        return 0 if bildir('İlan alarmı: deneme', 'Bu bildirim geldiyse kanal çalışıyor.', 3, tikla='https://www.upwork.com/nx/find-work/') else 1
    if komut == 'durum':
        return goster_durum()
    if komut == 'kuru':
        return calis(kuru=True)
    if komut:
        print(__doc__)
        return 2
    return calis()


if __name__ == '__main__':
    sys.exit(main(sys.argv))
