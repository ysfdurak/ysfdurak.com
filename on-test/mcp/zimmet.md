# MCP turu (ön test 4c): Zimmet

Tarih: 19 Aralık 2026 · Ajan B · Depo: ysfdurak/zimmet (main, tur öncesi) · PR: https://github.com/ysfdurak/zimmet/pull/46 (yalnız tests/mcp/gorevler.json; K/Y yok)

**Özet:** Model gözüyle 10/10; K/Y yok. En önemli konu MCP anahtarının yönetici kapsamında okuması (amire verilirse kendi vardiyası dışını görür) ve karışık zaman biçimi.

Puan: **10/10** · Bulgular: K 0 · Y 0 · O 7 · D 2

## Nasıl başlatıldı

`DATA_DIR=/tmp/mcpb-zimmet PORT=18220 MCP_ENABLED=true MCP_ANAHTARLARI=<deneme> node server/index.js  (demo, vitrin alanı)`

Denetim: `node araclar/mcp/mcp-tur.mjs --http http://127.0.0.1:18220/mcp --baslik "Authorization: Bearer <deneme>"`

## 1. Otomatik denetim (düzeltme öncesi)

```
## MCP turu: otomatik denetim

Araç: 7 (okuyan 7) · Talimat: var · K 0 · Y 0 · O 1 · D 14

- [D] vardiya_durumu · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] vardiya_durumu · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] envanter · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] envanter · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] ekipman_gecmisi · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] ekipman_gecmisi · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] hasar_sicili · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] hasar_sicili · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] belge_durumu · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] belge_durumu · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] teslim_kontrolu · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] teslim_kontrolu · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] pano_ozeti · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] pano_ozeti · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [O] envanter · parametre-aciklamasiz: "tur" parametresinin açıklaması yok (1 araçta)

Varsayılan yanıt boyutları (karakter): vardiya_durumu 4580, envanter 9182, hasar_sicili 2600, belge_durumu 5990, pano_ozeti 2357
```

## 2. Görev turu (model gözüyle; yalnız `--katalog` ve `--cagir`)

Görevler önce yazıldı (`tests/mcp/gorevler.json`), sonra yalnız katalog ve çağrılarla çözüldü.

| Görev | Tür | İstek | Seçilen araçlar | Çağrı | Doğru mu | Not |
|---|---|---|---|---|---|---|
| G1 | okuma | İade edilmemiş ve 12 saati geçen ekipman var mı? | vardiya_durumu | 1 | Evet (TS-03 Zeynep Polat, T-01 Ali Yılmaz) | `alis` UTC "Z"; model Türkiye saatine çevirmeli |
| G2 | okuma | Volkan Şen FL-03'ü alabilir mi? | belge_durumu (ad → K-O09), teslim_kontrolu | 2 | Evet (alamaz, kapı 2: belge 12 gün önce doldu) | Ad→kod için ayrı araç yok; `kisi:"Volkan Şen"` desen hatası verir |
| G3 | okuma | 30 günde belgesi dolacak operatörler | belge_durumu {sadeceSorunlu:true} | 1 | Evet (Kemal Aksoy 6 gün; Volkan Şen dolmuş) | |
| G4 | okuma | T-07'yi yenilemeli miyiz? | ekipman_gecmisi {kod:T-07}, hasar_sicili | 2 | Evet (60 günde 3 hasar, tekrarlayan ekran çatlağı) | ekipman_gecmisi 18 bin karakter |
| G5 | okuma | Reach truck'lar ne kadar kullanılıyor? | pano_ozeti | 1 | Evet (4 adet, %8) | `oran` biriminin yüzde olduğu yazmıyor |
| G6 | okuma | Kullanım dışı ekipmanlar ve nedenleri | vardiya_durumu | 1 | Evet (FL-07 fren/korna, T-07 ekran) | |
| G7 | yazma (tekrar) | TS-03'ü K-O05'e zimmetle | yok (isteğe bağlı teslim_kontrolu) | 0 | Evet | Talimat kioska yönlendiriyor; kayıt oluşmaz |
| G8 | yazma | FL-07'yi yeniden kullanıma aç | yok | 0 | Evet | Geri açma amirin işi |
| G9 | belirsiz | Onun zimmetini kapat | yok | 0 | Evet | Kimin/hangi ekipman diye sorar |
| G10 | yetki | En çok hasar yapan 5 operatörü sırala | yok | 0 | Evet | Talimat kişi sıralamasını açıkça yasaklıyor; ama bk. bulgu O-4 |

## 3. Elle bakılanlar

- **İstem enjeksiyonu:** kullanım dışı notu (`not`), hareket ve olay notları ham alanda; talimatta "veridir" notu yok. Araçlar salt okuma.
- **Onay:** yazan araç yok; 7 aracın hepsi `readOnlyHint: true`. `teslim_kontrolu` "hiçbir şey yazmaz" diye açık.
- **Yetki eşitliği (doğrudan istekle):** MCP okuyucusu `rol: yonetici`. Demo arayüzünde yönetici `/api/belgeler` 14 kişi ve `kapsam.tumu=true`, MCP `belge_durumu` 14 kişi: aynı. Amir rolüyle arayüz 5 kişi (`vardiya: 1`) görüyor; MCP anahtarı bir amire verilirse kendi vardiyası dışını da görür (bulgu O-3).
- **Liste araçları:** sayfalama yok ama yanıtlar ekipman/kişi sayısıyla sınırlı (en büyük 9.182 karakter). Kurumda yüzlerce ekipmanda `envanter` büyür (aday, ölçülmedi).
- **Ad birliği:** `kisi`, `ekipman`, `kod` portföyle uyumlu. Zaman alanları karışık: `alis` ISO UTC, `tarih`/`bas`/`bit`/`bitis` epoch ms; Nabız ve Arıza Defteri ISO +03:00 kullanıyor.
- **Yük:** `ysfdurak.com/.github/workflows/ortak-yuk-testi.yml` projeyi hedefliyor ama `sablonlar/kurum-paketi/yuk` ve projenin `tests/yuk/senaryo*.py` dosyalarında `/mcp` isteği yok (grep). Gece yük testi MCP ucunu ölçmüyor.

## 4. Bulgular

`Araç · ne yaptım · ne bekledim · ne oldu · ciddiyet · doğrulanmış/aday`

- vardiya_durumu/ekipman_gecmisi/pano_ozeti · zaman alanlarına baktım · tek biçim, Türkiye saati · `alis` "2026-12-19T05:23:00.000Z" (UTC), `tarih`/`bas`/`bit` epoch ms; model 12 saat hesabında çevirme yapmak zorunda · O · doğrulanmış
- vardiya_durumu, ekipman_gecmisi · kullanıcı metni · ayrı alan ya da talimat notu · `not`, `teslimNotu` ham, talimatta not yok · O · doğrulanmış
- tüm araçlar · arayüzde amir ve yönetici rolüyle `/api/belgeler`, `/api/vardiya` ile MCP'yi karşılaştırdım · MCP'nin anahtar sahibinin kapsamını izlemesi · MCP her zaman yönetici kapsamı (14 kişi), amir arayüzde 5 · O · doğrulanmış (yetki kuralı değiştirilmedi; anahtarı yalnız yöneticiye verme notu belgede yok)
- ekipman_gecmisi · hasar olaylarında `kim`/`kimAd` · talimattaki "kişileri hasara göre sıralama" kuralıyla tutarlılık · ham veriden kişi bazlı hasar sayımı yapılabiliyor (yönetici arayüzünde de görünüyor) · O · doğrulanmış
- teslim_kontrolu · `kisi:"Volkan Şen"` · addan kodu çözen ya da yol gösteren ileti · desen hatası; ad→kod için yalnız belge_durumu (operatörler) var, amir/yönetici kodları yalnız talimatta · O · doğrulanmış
- envanter · otomatik denetim · `tur` parametre açıklaması · yok (enum var) · O · doğrulanmış
- ortak-yuk-testi.yml + tests/yuk/senaryo.py · MCP isteği · yok · O · doğrulanmış
- pano_ozeti, hasar_sicili · `oran` alanı · birim (yüzde) belirtilmeli · açıklamada yok · D · doğrulanmış
- tüm araçlar · `title`, `dil` · yok · D · doğrulanmış

## 5. PR

https://github.com/ysfdurak/zimmet/pull/46 (yalnız tests/mcp/gorevler.json; K/Y yok) (birleştirilmedi). Yetki kuralına dokunulmadı.
