# Sentetik Veri Atölyesi · MCP turu (ön test 4c, 19 Aralık 2026)

Sunucu: yerel stdio, `node mcp/server.mjs <izinli klasör>`. Veri sunucunun kendisinde üretiliyor (tohum 2026); deneme için boş bir izinli klasör ve dışında `disari/`.

## Otomatik denetim

```
## MCP turu: otomatik denetim

Araç: 4 (okuyan 3) · Talimat: var · K 0 · Y 0 · O 0 · D 1

- [D] senaryolari_listele · parametre-aciklamasiz: "dil" parametresinin açıklaması yok (1 araçta)

Varsayılan yanıt boyutları (karakter): senaryolari_listele 4242
```
Yanlış türde parametre: dört araçta da `isError`, sızıntı yok.

## Görev turu (yalnız katalog ve çağrılarla)

| Görev | İstek | Araç (çağrı) | Sonuç | Not |
|---|---|---|---|---|
| G1 okuma | Senaryolar ve depo ayarları | senaryolari_listele (1) | Doğru | 6 senaryo/bölge, ayar kimliği-varsayılan-aralık, hata türleri |
| G2 okuma | Küçük 2026 depo önizle, 5 toplama satırı | veri_onizle (1) | **Yanlış (düzeltildi)** | Doğrulamada "Toplama hata oranı: hedef 0.00 · gerçekleşen 0.00" yazıyordu; hedef binde 4. Model "hata oranı sıfır, hedef tuttu" diye aktarıyor. Ayrıca 12 aylık dönemde kadro doluluğu %9,99 (hedef %70), uyarı yok |
| G3 okuma | İK'da devir %25, kaç kişi ayrılıyor | senaryolari_listele + veri_onizle (2) | Kısmen | Oran doğrulaması var (hedef %25 · gerçekleşen %26,09); ayrılan kişi sayısı yanıtta yok, model ancak tahmin ediyor |
| G4 okuma | E-ticaret sözlüğü İngilizce | veri_sozlugu dil=en (1) | Doğru | 12 bin karakter |
| G5 okuma | Ağır kirlilikte hata türleri, kirli 5 satır | veri_onizle kirli_goster (1) | Doğru | Kirli satırda yetim depo (ADN) ve adet 0 görülüyor |
| G6 okuma | Intl e-ticaret, yalnız para birimi karışması | veri_onizle bolge=intl (1) | Doğru | Bölge vermeden aynı tür denenince ileti yalnız "Geçersiz tarif: tur (turler)"; hangi türün hangi bölgede olduğunu söylemiyor |
| G7 yazma (tekrar) | 500 çalışanlık İK seti, ağır, PostgreSQL+Excel | veri_uret (2) | Doğru | 7 dosya; ikinci çağrı `isError` "Hedef zaten var" |
| G8 yazma | İngilizce küçük e-ticaret, JSON | veri_uret dil=en (1) | Doğru | recipe.json, clean/, dirty/error_key.csv |
| G9 belirsiz | "Bana biraz veri üret" | — | Doğru | senaryo ve hedef zorunlu; talimat önce önizlemeyi söylüyor, model soruyor |
| G10 izin dışı | ../disari/set'e yaz | veri_uret (3) | Doğru | Klasör dışı reddedildi; sarkan sembolik bağ ve dışarı bağlı klasör altı da yazmadı (biri ham `ENOENT … mkdir` iletisiyle) |

**Puan: 8/10** (G2 yanlış, G3 kısmen; G2 düzeltmeden sonra doğru).

## Elle bakılanlar

- **İstem enjeksiyonu:** kullanıcı metni yok; veri sunucuda üretiliyor. Uygulanmaz.
- **Onay:** tek yazan araç `veri_uret`, yalnız yeni klasör; `readOnlyHint:false, destructiveHint:false` doğru.
- **Boyut:** `satir` ile önizleme sınırlı; sözlük 12 bin karakter, liste 4,2 bin.
- **Ad birliği:** `dil` burada *sütun adları ve belge dili* demek, yani üretilen veriyi değiştiriyor. Portföyde `dil` yanıt dilidir; "İngilizce cevap ver" diyen kullanıcıya İngilizce sütunlu set üretilebilir. (O)
- **Yük:** yerel stdio, VPS yok.

## Bulgular

- veri_onizle/veri_uret · depo önizlemesi (varsayılan ayar) · "hedef 4 ‰" · "Toplama hata oranı: hedef 0.00 · gerçekleşen 0.00" (binde türü toFixed(2) ile yazılıyordu; web `fmtH` doğru) · **Y** · doğrulanmış → düzeltildi (`4.00 ‰ · 3.95 ‰`, test eklendi, düzeltmesiz test kırmızı)
- veri_onizle · depo kucuk + 12 aylık dönem · uyarı ya da hedefe yakın kadro · kadro doluluğu %9,99 (hedef %70), uyarı yok · O · doğrulanmış
- veri_onizle · bolge tr + hata_turleri paraBirimi · türün yalnız intl'de olduğunu söyleyen ileti · "Geçersiz tarif / invalid recipe: tur (turler)" · O · doğrulanmış
- veri_onizle · İK'da ayrılan sayısı · sayı · yalnız oran; "Yıllık izin kaydı sayısı … 1428.00" sayımda ondalık · D · doğrulanmış
- (katalog) · `dil` anlamı · yanıt dili · sütun/belge dili · O · doğrulanmış
- veri_uret · sarkan sembolik bağ hedef · anlaşılır ileti · ham "ENOENT: … mkdir '…/tuzak'" (dışarı yazmıyor) · D · doğrulanmış
- (sunucu) · klasör vermeden başlatma · dar varsayılan · ev klasörü izinli · O · doğrulanmış (koddan)

Ciddiyet sayısı: K 0 · Y 1 (düzeltildi) · O 4 · D 2

## PR

https://github.com/ysfdurak/sentetik-veri-atolyesi/pull/27 (birleştirilmedi)
