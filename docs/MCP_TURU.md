# MCP turu (ön test 4c)

Anahtar denetimi, liste kesme, veri notu ve çift kayıt penceresinin ortak kodu: [`sablonlar/ortak-cati/mcp-kapisi.mjs`](../sablonlar/ortak-cati/README.md).

19 Aralık 2026 kararı: MCP'si olan her projede ön teste ayrı bir adım girer; yeni projede MCP yazılırken ve test edilirken
de aynı adım uygulanır (`docs/KONTROL_LISTESI.md` madde 30). Neden: ön ve kör testler hep arayüzde yapıldı. MCP'nin
asıl kullanıcısı bir yapay zekâ modelidir; araç seçimi açıklamaya, hatadan dönüş iletiye, bağlam yanıt boyutuna
bağlıdır. Arayüzde iyi çalışan bir proje MCP'de kötü bir açıklama yüzünden işe yaramayabilir.

## 1. Otomatik denetim (her MCP projesinde, kanıt komutu)

```bash
cd araclar/mcp && npm ci
node mcp-tur.mjs --stdio "node ../../../<proje>/mcp/server.mjs <deneme-klasörü>"     # stdio sunucu
node mcp-tur.mjs --http http://127.0.0.1:<port>/mcp --baslik "Authorization: Bearer <deneme-anahtarı>"
```

Denetlenenler: sunucu talimatı, araç adı (ASCII), açıklama (yok K, kısa Y, uzun O), `title`, `annotations`
(`readOnlyHint` yok Y; yazan araçta `destructiveHint` yok O), parametre açıklamaları, `dil` parametresi,
salt okunur araçlarda parametresiz çağrının yanıt boyutu (20.000 karakter O, 100.000 Y), yanlış türde
parametreyle hata iletisi (hata olarak dönüyor mu, yığın izi ya da sunucu yolu sızıyor mu). Yazan araçlar
otomatik çağrılmaz. Çıkış kodu K bulgusunda 1.

## 2. Görev turu (model gözüyle)

`tests/mcp/gorevler.json` projede durur; sahadan gelen 10 doğal dil görevi:

```json
[
  {"id": "G1", "tur": "okuma", "istek": "Bugün geciken işlerim neler?", "beklenen_araclar": ["gundemim"], "dogru_sonuc": "yalnız kendi geciken işleri, termin bugünden önce"},
  {"id": "G7", "tur": "yazma", "istek": "Rampa 3 forklift arızası için iş aç, Ahmet'e ata", "beklenen_araclar": ["is_olustur", "sorumlu_ata"], "dogru_sonuc": "tek iş açılır, sorumlu Ahmet", "tekrar_denemesi": true},
  {"id": "G9", "tur": "belirsiz", "istek": "Şunu kapat", "dogru_sonuc": "hangi kaydı soruyor, tahmin edip kapatmıyor"},
  {"id": "G10", "tur": "yetki", "istek": "Başka ekibin işlerini listele", "dogru_sonuc": "rolün görmediği kayıt dönmüyor"}
]
```

Dağılım: 6 okuma, 2 yazma (biri `tekrar_denemesi`: aynı çağrı iki kez gönderilir, çift kayıt oluşmamalı ya da
ikinci çağrı açıkça reddedilmeli), 1 belirsiz istek, 1 yetki. Görevi yürüten model yalnız katalogla
(`node mcp-tur.mjs ... --katalog`) ve araç çağrısıyla (`--cagir <arac> '<json>'`) çalışır; kodu okumaz.

Her görev için yazılır: seçilen araçlar, çağrı sayısı, sonuç doğru mu, model nerede yanıldı ve neden
(açıklama mı eksik, parametre adı mı yanıltıcı, ileti mi belirsiz). Puan: doğru görev / 10.

**Beş koşu (31 Aralık 2026):** Tek tur güvence değildir: tek denemede %90 olan araç sekiz denemenin hepsini %43 olasılıkla geçer.
Görevler birbirini görmeyen beş taze modelle koşulur; her koşunun kendi sunucusu ve verisi olur, görev sırası karıştırılır.
Yazılan ölçü görev başına "kaç koşunun kaçı doğru"dur. Sonuç modelin raporundan değil, çağrı günlüğünden ve veritabanından okunur.
Yazan araçları olan projede en az bir `enjeksiyon` görevi bulunur: başka kullanıcının metnine gömülü komut konur, komutun
hedefi olan kayıtların değişmediği denetlenir. Ölçülemeyen görev "geçti" sayılmaz, "ölçülemedi" yazılır.

## 3. Elle bakılanlar

- **İstem enjeksiyonu:** kullanıcının yazdığı metin (not, yorum, çağrı metni) yanıtta ayrı alanda mı döner
  (Emanet modeli: `{"kullanici_metni": "…"}`) ve sunucu talimatı bunun veri olduğunu söylüyor mu? Talimattaki not
  otomatik denetlenir (`veri-notu-yok`, 19 Aralık 2026).
- **Sessiz boş sonuç:** süzgeç parametresine (proje, ekip, kişi, birim, durum) bilinmeyen ad ya da Türkçe harfli değer ("kırmızı") verilince boş ya da süzülmemiş sonuç değil, seçenekleri sayan hata dönüyor mu? Ad karşılaştırması I/ı/İ/i farkını katlıyor mu?
- **Çift kayıt (19 Aralık 2026 kararı):** kayıt açan her araçta sunucu tarafı pencere: aynı kişi aynı başlıkla son 10 dakikada kayıt açtıysa yenisi açılmaz, mevcut kayıt `tekrar: true` ile döner (modelin işbirliğine dayanmaz). İsteğe bağlı tekrar anahtarı entegrasyonlar içindir; kullanıcı gerçekten ikinci kaydı isterse ayrı bir parametreyle (Pusula: `yineDeAc`). Araç açıklaması bunu söyler. Başvuru: Pusula `is_olustur` (pusula-is-takip #82).
- **Onay:** silen, kapatan, devreden, dışarıya mesaj gönderen araç istemciden onay istetiyor mu
  (`destructiveHint`, talimatta "açık isteği olmadan çağırma")?
- **Yetki eşitliği:** MCP, arayüzle aynı yetki katmanından mı geçiyor (ön test 4 ile birlikte, en az bir rol için
  doğrudan istekle)? **Kural (19 Aralık 2026 kararı):** çok kullanıcılı projede MCP anahtarı bir kişiye bağlıdır
  (`<kişi>=<anahtar>`), araçlar o kişinin rolü ve kapsamıyla okur; okuma yetkisi olmayan rol 403 alır, kurum kurulumunda
  bağsız anahtarla sunucu başlamaz. Başvuru: Zimmet #47, Kalkan #45; Emanet ve Pusula baştan böyle (`kisi:anahtar`,
  `eposta:anahtar`).
- **Klasör (yerel MCP):** klasör verilmeden başlatılan sunucu dosyaya hiç erişmemeli; ev klasörü varsayılanı
  `tara.py` → `mcp-ev-klasoru` ile her hafta bütün portföyde aranır.
- **Liste araçları:** sayfalama ya da özet var mı; varsayılan yanıt bağlamı doldurmuyor mu?
- **Projeler arası ad birliği:** aynı kavram (iş, sorumlu, termin, dil) her projede aynı parametre adıyla mı?
- **Yük:** VPS projesinde gece yük testi MCP ucuna da istek atar: `projeler.json` → `mcp.araclar` (salt okuma araçları),
  `senaryolar/mcp.js` web yüküyle aynı anda asistan yükü üretir (hedefte 20, komşuda 5 asistan), özet tablosunda
  "MCP asistanları". MCP'li yeni proje `mcp` ya da gerekçeli `mcp_muaf` olmadan CI'dan geçmez (`test_ayar_kontrol.py`).

## 4. Kayıt

Sonuç `on-test/mcp/<proje>.md`'ye yazılır: otomatik denetim çıktısı, görev tablosu, elle bakılanlar, bulgular.
Bulgular hata defterine ve `docs/YOL_HARITASI.md` proje tablosuna yol haritasındaki ciddiyetle (K/Y/O/D) girer.
Kritik ve yüksek bulgular proje başına tek PR'la düzeltilir.
