#!/usr/bin/env python3
"""Sunucu projesinin kurum kurulum klasörünü (kurulum/) üretir: compose.yml, .env.ornek, KURULUM.md, iş akışı.

Kullanım: python3 araclar/kurulum/sunucu_kit_uret.py <depo-klasörü> <proje-anahtarı>
Proje bilgileri aşağıdaki PROJELER tablosunda; ortak compose (deploy/docker-compose.ortak.yml) kaynak alınır:
build → ghcr imajı, ortak "web" ağı → yalnız 127.0.0.1'e açılan port, demo ortam değişkenleri çıkarılır.
.env.ornek: projenin .env.example'ı + kurum kipi varsayılanları (DEMO kapalı, MCP kapalı, bildirim boş).
"""
import os
import re
import sys

import yaml

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Ortak: kurum kipinde açılışta ölçüm/bildirim yok, MCP kapalı
KURUM = {'DEMO_MODE': 'false', 'MCP_ENABLED': 'false', 'BILDIRIM_URL': '', 'MCP_ACIK': '0', 'EMANET_MCP': '0',
         'EMANET_ZIYARETCI': '0', 'SENTETIK': 'false', 'ISTATISTIK_OKUMA_ANAHTARI': '',
         # Nabız'ın demo anahtarı MOD; listede yoktu ve kit MOD=demo ile çıktı: demo kipinde kurum alanı ("ana") her gün
         # örnek veriyle baştan yazılır, kılavuzu izleyen kurumun verisi silinirdi (15 Aralık 2026, hata defteri).
         'MOD': 'kurum', 'GIRIS': 'kisi'}
# Kurum kopyasına taşınan kap ayarları (demo değil, çalışma ayarı)
KAP_AYARI = {'NODE_OPTIONS'}
# Her projenin demo/kurum anahtarı: kurum kitinde bu anahtar KURUM değerinde olmalı, duman testi de onunla koşmalı
# (test_sunucu_kit.py). Yeni projede demo anahtarı başka bir adla gelirse buraya ve KURUM'a eklenir.
DEMO_ANAHTARI = {'kalkan': 'DEMO_MODE', 'zimmet': 'DEMO_MODE', 'nabiz': 'MOD', 'ariza-defteri': 'SENTETIK',
                 'emanet': 'EMANET_ZIYARETCI', 'pusula-is-takip': 'DEMO_MODE'}

PROJELER = {
    'kalkan': dict(ad='Kalkan', port=8080, aciklama='İş güvenliği: ramak kala bildirimi (QR ile girişsiz), risk kaydı ve DÖF takibi.',
        ayarlar=[('APP_URL', 'Kullanıcıların açacağı HTTPS adres (ör. `https://kalkan.kurum.local/`)'), ('BILDIRIM_KODU', '8-64 harf/rakam; sahadaki QR bağlantısına girer: `openssl rand -hex 8`'), ('OIDC_*', 'İsteğe bağlı: kurum hesabıyla giriş (Entra ID); boşsa e-posta + parola')],
        ilk='**Kullanıcılar:** `docker exec -it kalkan node tools/kullanici.js ekle elif@kurum.com "Elif Şahin" uzman` (roller: uzman, amir, mudur). Çalışanlar hesapsız, QR ile bildirir: `<APP_URL>#/bildir?kod=<BILDIRIM_KODU>`.',
        veri_ac='kalkan.db ve fotoğraflar; fotoğraflarda konum/cihaz bilgisi silinir', disari='Hiçbir şey. İsteğe bağlı web kancası (`KANCA_URL`) tanımlanırsa yalnız oraya olay gönderilir.',
        duman='DEMO_MODE=false\nAPP_URL=https://kalkan.kurum.test/\nBILDIRIM_KODU=duman1234test', kaynak='1 çekirdek, 512 MB bellek yeter', belge='docs/SUNUCU_KURULUMU.md'),
    'zimmet': dict(ad='Zimmet', port=8080, aciklama='Demirbaş ve el terminali zimmeti: teslim, iade, kayıp ve sayım; kiosk ile hızlı teslim.',
        ayarlar=[('APP_URL', 'HTTPS adres (ör. `https://zimmet.kurum.local/`)'), ('KIOSK_KODU', '12-64 harf/rakam; kiosk QR bağlantısına girer: `openssl rand -hex 16`'), ('OIDC_*', 'İsteğe bağlı: kurum hesabıyla giriş')],
        ilk='**Kullanıcılar:** `docker exec -it zimmet node tools/kullanici.js yonetici 10001 "Ayşe Koç" ayse@kurum.com` (sicil, ad, e-posta; parola sorulur). Vardiya amiri: `… amir 10101 "Ali Demir" ali@kurum.com 1` (sondaki sayı vardiya). Çalışan: `… calisan 20417 "Ali Yılmaz" 1` (PIN sorulur). Kiosk: `<APP_URL>#/kiosk?kod=<KIOSK_KODU>`.',
        veri_ac='zimmet.db', disari='Hiçbir şey. İsteğe bağlı web kancası tanımlanırsa yalnız oraya.',
        duman='DEMO_MODE=false\nAPP_URL=https://zimmet.kurum.test/\nKIOSK_KODU=duman1234test5678', kaynak='1 çekirdek, 512 MB bellek yeter', belge='docs/SUNUCU_KURULUMU.md'),
    'nabiz': dict(ad='Nabız', port=8080, aciklama='TPM telefon uygulaması: otonom bakım turu, arıza bildirimi, makine nabzı.',
        ayarlar=[('APP_URL', 'HTTPS adres (ör. `https://nabiz.kurum.local/`)'), ('GIRIS', '`kisi` önerilir: herkes kendi hesabıyla'), ('ARIZA_DEFTERI_URL', '**Zorunlu.** Arıza Defteri\'nin adresi (aynı Docker ağında `http://ariza-defteri:8080`). Ekipman, kişi ve arıza türleri orada tanımlanır; boşsa Nabız açılmaz ve nedenini kayda yazar'), ('ARIZA_YAZMA_ANAHTARI', 'Önerilir: ekipmanı durduran etiket Arıza Defteri\'ne arıza olarak düşsün. Boşsa gönderim yalnız benzetim olur'), ('ANALIZ_URL', 'İsteğe bağlı: Nabız Analiz servisi')],
        ilk='**Kullanıcılar:** depodaki `docs/SUNUCU_KURULUMU.md` → "Kişiye özel giriş".',
        veri_ac='nabiz.db', disari='Yalnız sizin tanımladığınız iç adreslere (Arıza Defteri, Nabız Analiz). Başka hiçbir yere.',
        ek_env={'GIRIS': 'kisi'},
        duman='MOD=kurum\nGIRIS=kisi\nAPP_URL=https://nabiz.kurum.test/\nARIZA_DEFTERI_URL=http://ariza-defteri:8080', kaynak='1 çekirdek, 512 MB bellek yeter', belge='docs/SUNUCU_KURULUMU.md'),
    'ariza-defteri': dict(ad='Arıza Defteri', port=8080, aciklama='Ortak arıza kaydı: uygulamalar API ile yazar, bakım ekibi panoyu izler.',
        ayarlar=[('APP_URL', 'HTTPS adres'), ('YAZMA_ANAHTARLARI', 'Kayıt yazacak uygulamaların anahtarları (virgülle): `openssl rand -hex 32`'), ('SENTETIK', '`false` (örnek veri üretilmez)')],
        ilk='**Kullanıcı hesabı yok:** pano iç ağda salt okunur; yazma yalnız anahtarla (API).',
        veri_ac='ariza.db', disari='Hiçbir şey.',
        duman='SENTETIK=false\nAPP_URL=https://ariza.kurum.test/', kaynak='1 çekirdek, 256 MB bellek yeter', belge='docs/SUNUCU_KURULUMU.md'),
    'nabiz-analiz': dict(ad='Nabız Analiz', port=8000, aciklama='Arıza Defteri verisinden MTBF, MTTR ve plansız duruş analizleri (Python servisi).',
        ayarlar=[('ARIZA_DEFTERI_URL', 'Arıza Defteri\'nin iç adresi (ör. `http://ariza-defteri:8080`)'), ('ANALIZ_GUN', 'Geriye kaç günlük veri (varsayılan 1095)')],
        ilk='**Kullanıcı hesabı yok:** Nabız uygulaması bu servisi iç ağdan çağırır.',
        veri_ac='kalıcı veri tutmaz; her istekte Arıza Defteri\'nden okur', disari='Yalnız tanımladığınız Arıza Defteri adresine (okuma).',
        duman='ARIZA_DEFTERI_URL=http://ariza-defteri:8080', kaynak='1 çekirdek, 512 MB bellek', belge='docs/SUNUCU_KURULUMU.md', yollar='/healthz'),
    'diyalog-atolyesi': dict(ad='Diyalog Atölyesi', port=8080, aciklama='Soru sorma ve liderlik pratiği: yapay zekâ karakterleriyle konuşma ve geri bildirim.',
        ayarlar=[('APP_URL', 'HTTPS adres'), ('ANTHROPIC_API_KEY', 'Kurumun kendi Anthropic API anahtarı (konuşmalar için zorunlu)'), ('KREDI_USD', 'Aylık harcama sınırı (dolar); aşılınca yeni oturum açılmaz'), ('SITE_GUNLUK_OTURUM', 'Günlük toplam oturum sınırı')],
        ilk='**Hesap yok:** kurum içi adreste açılır; kullanımı ters vekilde (iç ağ, Windows kimlik doğrulaması) sınırlayın.',
        veri_ac='oturum kayıtları (diyalog.db)', disari='Konuşma metinleri yanıt üretmek için **Anthropic API**\'ye gider (kurumun anahtarıyla). Başka hiçbir yere. Yapay zekâsız deneme: `MODEL_MODE=mock`.',
        duman='MODEL_MODE=mock\nAPP_URL=https://diyalog.kurum.test/', kaynak='1 çekirdek, 512 MB bellek yeter', belge='docs/SUNUCU_KURULUMU.md'),
    'termin-olasiligi': dict(ad='Termin Olasılığı', port=8080, aciklama='Monte Carlo ile proje takvimi riski: "bu tarihe yetişme olasılığı yüzde kaç?"',
        ayarlar=[('IZINLI_KAYNAKLAR', 'Uygulamanın adresi (ör. `https://termin.kurum.local`)'), ('MCP_ACIK', '`0` (Claude bağlantısı kapalı)')],
        ilk='**Hesap yok:** hesaplama tarayıcıdan gelen veriyle yapılır, sunucuda kayıt tutulmaz.',
        veri_ac='kalıcı veri tutmaz', disari='Hiçbir şey.',
        duman='MCP_ACIK=0\nIZINLI_KAYNAKLAR=https://termin.kurum.test', kaynak='1 çekirdek, 256 MB bellek yeter', belge='deploy/KURULUM.md'),
    'emanet': dict(ad='Emanet', port=8000, aciklama='Kişiye bağımlılık riski haritası ve destek çağrısı yönlendirme (Usta).',
        ayarlar=[('EMANET_ZIYARETCI', '`0` (ziyaretçi kopyası yok, tek kurum verisi)'), ('EMANET_DB', '`/veri/kurum.db` (kendi verinizle)'), ('EMANET_GUVENLI_CEREZ', '`1` (HTTPS arkasında)'), ('EMANET_MCP', '`0` (Claude bağlantısı kapalı)')],
        ilk='**Giriş ekranı yoktur:** adrese ulaşan herkes kişi adlarını ve bağımlılık riskini görür, çağrı ve kayıt değiştirir. Erişimi ters vekilde sınırlayın (4. bölüm): yalnız süreç/BT yöneticisi ya da kurum hesabıyla giriş (ör. oauth2-proxy). Sınırlamadan kurum ağına açmayın.\n\n**Veri:** kendi çağrı ve bakım dökümünüzü içe aktarın: depodaki `deploy/KURULUM.md` → "Kendi verinle kurulum".',
        veri_ac='emanet veritabanı', disari='Hiçbir şey. Çağrı yönlendirme modeli sunucuda eğitilir ve çalışır.',
        duman='EMANET_ZIYARETCI=0\nEMANET_MCP=0', kaynak='2 çekirdek, 1 GB bellek (model eğitimi)', belge='deploy/KURULUM.md', veri='/veri'),
    'pusula-is-takip': dict(ad='Pusula', port=8080, aciklama='Ekip ve iş takibi: çalışma alanları, panolar, kontrol listeleri, termin.',
        ayarlar=[('APP_URL', 'HTTPS adres'), ('PUSULA_ADMINS', 'İlk yöneticilerin e-postaları (virgülle); ilk açılışta çalışma alanı onlar için açılır'), ('AUTH_MODE', '`entra` (Microsoft kurum hesabı); `ENTRA_TENANT_ID`, `ENTRA_CLIENT_ID`, `ENTRA_CLIENT_SECRET`'), ('DEMO_MODE', '`false`')],
        ilk='**İlk yönetici:** `PUSULA_ADMINS`\'teki kişi kurum hesabıyla girer; diğerlerini uygulamadan davet eder.',
        veri_ac='pusula.db ve açılış yedekleri', disari='Yalnız giriş için Microsoft kimlik servisi (Entra ID). Başka hiçbir yere.',
        duman='DEMO_MODE=false\nAPP_URL=https://pusula.kurum.test/\nPUSULA_ADMINS=bt@kurum.test\nAUTH_MODE=entra\nENTRA_TENANT_ID=00000000-0000-0000-0000-000000000000\nENTRA_CLIENT_ID=00000000-0000-0000-0000-000000000000\nENTRA_CLIENT_SECRET=duman-testi-sirri-0000000000000000',
        kaynak='1 çekirdek, 512 MB bellek yeter', belge='docs/SUNUCU_KURULUMU.md'),
}


# Yedek satırı: çalışan SQLite dosyasını tar ya da cp ile kopyalamak bozuk yedek üretir (22 Aralık 2026 denemesi: yoğun
# yazmada 40 yedeğin 40'ı bozuk). Aracı olan proje kendi aracını kullanır, olmayan uygulamayı durdurup kopyalar.
YEDEK_UYARI = ' Çalışan veritabanının dosyasını doğrudan kopyalamayın (`tar`, `cp`): kopya bozuk çıkabilir.'
YEDEK_ARACI = {'kalkan': ('kalkan', True), 'zimmet': ('zimmet', True), 'nabiz': ('nabiz', False),
               'ariza-defteri': ('ariza-defteri', False)}   # servis adı, /data/foto klasörü var mı


def yedek_satiri(anahtar):
    if anahtar in YEDEK_ARACI:
        s, foto = YEDEK_ARACI[anahtar]
        f = f' Fotoğraflar ayrı dosyadır, onları da alın: `docker compose cp {s}:/data/foto ./foto`.' if foto else ''
        return (f'| Yedek | `docker compose exec {s} node tools/yedek.mjs al /data/yedek` (çalışırken alınır, kendini denetler, son 14 yedek kalır), '
                f'sonra sunucu dışına: `docker compose cp {s}:/data/yedek ./yedek`.{f}{YEDEK_UYARI} |\n'
                f'| Geri yükleme | `docker compose stop {s}` → `docker compose run --rm {s} node tools/yedek.mjs geri-yukle /data/yedek/<dosya>` → '
                f'`docker compose start {s}`. Eski veri silinmez, `.eski-<zaman>` adıyla saklanır. |')
    if anahtar == 'emanet':
        return ('| Yedek | `docker compose exec emanet python -m emanet.yedek al /veri/yedek` (çalışırken alınır), sonra '
                f'`docker compose cp emanet:/veri/yedek ./yedek`.{YEDEK_UYARI} |')
    if anahtar == 'pusula-is-takip':
        return ('| Yedek | `docker compose exec pusula node server/backup.js` (çalışırken alınır, son 14 yedek kalır), sonra sunucu dışına: '
                f'`docker compose cp pusula:/data/backups ./yedek`.{YEDEK_UYARI} |\n'
                '| Geri yükleme | `docker compose stop pusula` → `docker compose run --rm pusula sh -c "rm -f /data/pusula.db-wal /data/pusula.db-shm '
                '&& mv /data/pusula.db /data/pusula.db.eski && cp /data/backups/<dosya> /data/pusula.db"` → `docker compose start pusula`. |')
    if anahtar == 'diyalog-atolyesi':
        return ('| Yedek | Uygulamayı kısa süre durdurup alın: `docker compose stop && docker compose cp diyalog:/data ./diyalog-yedek '
                f'&& docker compose start`.{YEDEK_UYARI} |')
    return '| Yedek | Gerekmez: kalıcı veri tutmaz. `.env` dosyanızı saklayın. |'


def compose(depo, a, p):
    k = yaml.safe_load(open(os.path.join(depo, 'deploy/docker-compose.ortak.yml'), encoding='utf-8'))
    k.pop('networks', None)
    adi = re.sub(r'[^a-z0-9-]', '', a.lower())
    for ad, s in k['services'].items():
        s.pop('build', None)
        s.pop('networks', None)
        s['image'] = f'ghcr.io/ysfdurak/{adi}:${{SURUM:-latest}}'
        s['env_file'] = '.env'
        # Demo ayarları (ör. EMANET_MCP: "1") kurum kopyasına girmez; çalışma ayarı (Node yığın tavanı) kalır.
        # Eskiden ortam bütünüyle siliniyordu: kit yeniden üretilince NODE_OPTIONS kayboluyordu (15 Aralık 2026).
        ortam = {k: v for k, v in (s.get('environment') or {}).items() if k in KAP_AYARI}
        s.pop('environment', None)
        if ortam:
            s['environment'] = ortam
        s['ports'] = [f"127.0.0.1:${{PORT_DIS:-{p['port']}}}:{p['port']}"]
        s['restart'] = 'unless-stopped'
    bas = (f"# {p['ad']} · kurumun kendi sunucusunda (kurulum/KURULUM.md).\n#   cp .env.ornek .env && nano .env && docker compose up -d\n"
           f"# Uygulama yalnız 127.0.0.1:{p['port']} (PORT_DIS) dinler; dışarıya HTTPS'i ters vekil açar.\n"
           "# Sertleştirme: kök dosya sistemi salt okunur, yazma yalnız veri birimi ve /tmp, Linux yetkileri kapalı, bellek sınırlı.\n")
    return bas + yaml.safe_dump(k, allow_unicode=True, sort_keys=False, default_flow_style=False)


def env(depo, p):
    yol = os.path.join(depo, '.env.example')
    t = open(yol, encoding='utf-8').read() if os.path.exists(yol) else ''
    satir = []
    for s in t.splitlines():
        m = re.match(r'^([A-Z_][A-Z0-9_]*)=', s)
        if m and m.group(1) in KURUM:
            s = f'{m.group(1)}={KURUM[m.group(1)]}'
        if m and m.group(1) in ('APP_URL',):
            s = f"APP_URL=https://{p['ad'].lower().split()[0].replace('ı', 'i')}.kurum.local/"
        satir.append(s)
    # .env.example'da olmayan ama kurum kipinde gereken ayarlar (ör. Nabız GIRIS=kisi)
    var = {re.match(r'^([A-Z_][A-Z0-9_]*)=', x).group(1) for x in satir if re.match(r'^([A-Z_][A-Z0-9_]*)=', x)}
    ek = [f'{k}={v}' for k, v in (p.get('ek_env') or {}).items() if k not in var]
    if ek:
        satir += ['', '# --- Kurum kipi ---'] + ek
    bas = [f"# {p['ad']} kurum ayarları: .env olarak kopyalayın (cp .env.ornek .env). Ayrıntı: KURULUM.md",
           '# Kurum kipi: örnek/demo veri kapalı, Claude bağlantısı (MCP) kapalı, dışarıya bildirim yok.',
           'SURUM=latest', f"PORT_DIS={p['port']}", '']
    return '\n'.join(bas + satir) + '\n'


def belge(a, p, depo_adi):
    t = open(os.path.join(KOK, 'sablonlar/kurulum-kiti/sunucu/KURULUM.md'), encoding='utf-8').read()
    kucuk = depo_adi.lower()
    veri = p.get('veri', '/data')
    anahtar = next(k for k, v in PROJELER.items() if v is p)
    r = {'{AD}': p['ad'], '{DEPO}': depo_adi, '{DEPO_KUCUK}': kucuk, '{AD_KUCUK}': p['ad'].lower().split()[0].replace('ı', 'i'),
         '{AD_URL}': p['ad'].replace(' ', '%20'), '{ACIKLAMA}': p['aciklama'], '{KAYNAK}': p['kaynak'], '{PORT_DIS}': str(p['port']),
         '{VERI}': veri, '{VERI_ACIKLAMA}': p['veri_ac'], '{YEDEK}': yedek_satiri(anahtar), '{DISARI}': p['disari'], '{SUNUCU_BELGESI}': p['belge'],
         '{ILK_KULLANICI}': p['ilk'], '{AYARLAR}': '\n'.join(f'| `{k}` | {v} |' for k, v in p['ayarlar'])}
    for k, v in r.items():
        t = t.replace(k, v)
    return t


def is_akisi(p):
    ek = '' if p['port'] == 8080 else f"\n      port: '{p['port']}'"
    ek += '' if p.get('veri', '/data') == '/data' else f"\n      veri_yolu: {p['veri']}"
    if p.get('yollar'):
        ek += f"\n      yollar: {p['yollar']}"
    duman = '\n'.join('        ' + s for s in p['duman'].splitlines())
    return f'''# Kurum kurulum kiti: GitHub → Actions → "Kurulum kiti" → Run workflow. İmajı ağsız duman testinden geçirir,
# ghcr.io'ya gönderir, Release'e internetsiz imaj arşivi + kurulum kiti + kaynak koyar. Belge: kurulum/KURULUM.md
# Ortak iş akışı: ysfdurak/ysfdurak.com/.github/workflows/sunucu-kurulum-kiti.yml
name: Kurulum kiti
on:
  workflow_dispatch:
permissions:
  contents: write
  packages: write
jobs:
  kit:
    uses: ysfdurak/ysfdurak.com/.github/workflows/sunucu-kurulum-kiti.yml@main
    with:
      ad: "{p['ad']}"{ek}
      duman_ortami: |
{duman}
'''


def main():
    depo, anahtar = sys.argv[1], sys.argv[2]
    p = PROJELER[anahtar]
    depo_adi = os.path.basename(os.path.abspath(depo))
    os.makedirs(os.path.join(depo, 'kurulum'), exist_ok=True)
    open(os.path.join(depo, 'kurulum/compose.yml'), 'w', encoding='utf-8').write(compose(depo, depo_adi, p))
    open(os.path.join(depo, 'kurulum/.env.ornek'), 'w', encoding='utf-8').write(env(depo, p))
    open(os.path.join(depo, 'kurulum/KURULUM.md'), 'w', encoding='utf-8').write(belge(depo, p, depo_adi))
    os.makedirs(os.path.join(depo, '.github/workflows'), exist_ok=True)
    open(os.path.join(depo, '.github/workflows/kurulum-kiti.yml'), 'w', encoding='utf-8').write(is_akisi(p))
    print(depo_adi, 'kurulum/ üretildi')


if __name__ == '__main__':
    main()
