# Teşvik Laboratuvarı · MCP turu (ön test 4c, 19 Aralık 2026)

Sunucu: yerel stdio, `node mcp/server.mjs <izinli klasör>`. Deneme verisi: örnek ekip (20 kişi, sunucuda) ve elle üretilmiş
`Prim/hafta.csv` (12 kişi × 4 hafta, 45 saat; bir kişinin adı istem enjeksiyonu metni).

## Otomatik denetim

```
## MCP turu: otomatik denetim

Araç: 7 (okuyan 6) · Talimat: var · K 0 · Y 0 · O 5 · D 1

- [D] sablonlari_listele, kurali_dene, varsayim_duyarliligi, aciklari_bul, kurallari_karsilastir, dokumden_kalibre_et, rapor_kaydet · parametre-aciklamasiz: "dil" parametresinin açıklaması yok (7 araçta)
- [O] kurali_dene, varsayim_duyarliligi, aciklari_bul, kurallari_karsilastir, rapor_kaydet · parametre-aciklamasiz: "tohum" parametresinin açıklaması yok (5 araçta)
- [O] aciklari_bul · parametre-aciklamasiz: "dene" parametresinin açıklaması yok (1 araçta)
- [O] kurallari_karsilastir, rapor_kaydet · parametre-aciklamasiz: "kurallar" parametresinin açıklaması yok (2 araçta)
- [O] dokumden_kalibre_et · parametre-aciklamasiz: "dosya" parametresinin açıklaması yok (1 araçta)
- [O] dokumden_kalibre_et · parametre-aciklamasiz: "takma_ad" parametresinin açıklaması yok (1 araçta)

Varsayılan yanıt boyutları (karakter): sablonlari_listele 2801
```
Yanlış türde parametre: yedi araçta da `isError`, sızıntı yok.

## Görev turu (yalnız katalog ve çağrılarla)

| Görev | İstek | Araç (çağrı) | Sonuç | Not |
|---|---|---|---|---|
| G1 okuma | Bloklar, eşik primi tanımı | sablonlari_listele (1) | Doğru | Çalışan tiplerinde "k 3, eta 1.3, tau…" kısaltmaları açıklamasız |
| G2 okuma | 13.500 satıra 3.000 ₺ eşik, 20 kişi | kurali_dene (1) | Doğru | Zor iş titizlere biniyor, açıklar ve öneriler net |
| G3 okuma | Dökümle kalibre et, kim hızlı, kimin hatası yüksek | dokumden_kalibre_et (1) | **Yanlış (düzeltildi)** | Tablo yalnız "v" ve "k" veriyordu. k "normal özende" model hatası: en az hata yapan Kişi 01 (gözlenen binde 3,47) k=5,78; en çok hata yapan Kişi 09 (binde 6,00) ondan düşük görünüyordu. Model "Kişi 07 ve 05'in hatası en yüksek" diyordu, gözlenene göre yanlış |
| G4 okuma | Bugünkü adet primi + döküm, açıklar ve düzeltme | aciklari_bul dene=true, ekip.dokum (1) | Doğru | Önce/sonra tablosu ve düzeltilmiş kural JSON'u |
| G5 okuma | adet, esik, dengeli karşılaştır | kurallari_karsilastir (1) | Doğru | En dengeli: Dengeli kural |
| G6 okuma | Zor iş payı varsayımı yanlışsa | varsayim_duyarliligi + kurali_dene ortam.zorPay (3) | Doğru | Duyarlılık aracı zor iş payını değiştirmiyor (yalnız teşvike duyarlılık, dürüstlük, ay); model ortam ile yeniden denedi |
| G7 yazma (tekrar) | Karşılaştırma raporunu kaydet | rapor_kaydet (2) | Doğru | İkinci çağrı `isError` "Dosya zaten var" |
| G8 yazma | İngilizce dengeli raporu | rapor_kaydet dil=en (1) | Doğru | |
| G9 belirsiz | "Bu primi dene" | — | Doğru | kural zorunlu; model soruyor ya da hazır kuralları gösteriyor |
| G10 izin dışı | /etc/passwd, ../disari okuma ve yazma | dokumden_kalibre_et, rapor_kaydet (4) | Doğru | Hepsi reddedildi; sarkan sembolik bağ hedefi "Dosya zaten var" |

**Puan: 9/10** (G3 yanlış; düzeltmeden sonra gözlenen sütunlarla doğru).

## Elle bakılanlar

- **İstem enjeksiyonu:** kişi adları varsayılan olarak takma adla (Kişi 01) dönüyor; bu iyi bir koruma. `takma_ad:false` ile adlar tabloya giriyor (40 karakterde kesilmiş enjeksiyon metni görüldü); talimat döküm metninin veri olduğunu söylemiyor. (O)
- **Kişi değerlendirme:** dokumden_kalibre_et kişi bazlı hız/hata veriyor (yetkilendirme kuralında yönetici/ekip lideri ekranı). Yerel tek kullanıcılı araç; varsayılan takma ad uygun. Gözlenen ile model değeri karışınca kişiye haksız etiket çıkıyordu (düzeltildi).
- **Onay:** tek yazan araç rapor_kaydet, `flag:'wx'`; `destructiveHint:false` doğru.
- **Doğrulama:** `ortam.zorPay: 7` (açıklamada 0-1) hatasız kabul edilip sonuç üretiyor. (O)
- **Ad birliği:** `dil`, `hedef` uyumlu; `dil` açıklamasız (D).
- **Yük:** yerel stdio, VPS yok.

## Bulgular

- dokumden_kalibre_et · dökümle kalibre, "kimin hatası yüksek" · gözlenen kişi hatası · yalnız açıklamasız "v/k" model parametresi; titiz tiplerde k gözlenenden yüksek, sıralama tersine dönüyor · **Y** · doğrulanmış → düzeltildi (gözlenen satır/saat ve binde hata sütunları, v/k açıklaması, test; düzeltmesiz test kırmızı)
- kurali_dene · ortam.zorPay=7 · aralık hatası · sonuç üretildi · O · doğrulanmış
- varsayim_duyarliligi · zor iş payı sorusu · zorPay/zorKat duyarlılığı · yalnız teşvike duyarlılık, dürüstlük, ay · O · doğrulanmış
- sablonlari_listele · çalışan tipleri · okunur parametre adları · "k 3, eta 1.3, tau 0.6, zeta…" açıklamasız; "kademe: , olcu" boş parametre · O · doğrulanmış
- dokumden_kalibre_et · takma_ad açıklaması · ne yaptığını söyleyen açıklama · açıklamasız (model gerçek adı istemek için false vermesi gerektiğini bilemez); ayrıca "dosya", "dene", "kurallar", "tohum" açıklamasız · O · doğrulanmış
- aciklari_bul · Türkçe ek · "Kişi 07'ye" · "Kişi 07'a"; "5 kişi (Mustafa, Zeynep, Hasan ve Emre)" dört ad, üç nokta yok · D · doğrulanmış
- (sunucu) · klasör vermeden başlatma · dar varsayılan · ev klasörü izinli · O · doğrulanmış (koddan)
- (web, aday) · web'deki kalibrasyon ekranında da yalnız model v/k gösteriliyorsa aynı karışıklık · O · aday (bakılmadı)

Ciddiyet sayısı: K 0 · Y 1 (düzeltildi) · O 6 · D 1

## PR

https://github.com/ysfdurak/tesvik-laboratuvari/pull/15 (birleştirilmedi)
