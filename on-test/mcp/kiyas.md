# Kıyas · MCP turu (ön test 4c, 19 Aralık 2026)

Sunucu: yerel stdio, `node mcp/server.mjs <izinli klasör>`. Deneme verisi: `web/js/sample.js` örneğinden üretilen iki CSV
(Yıldız Ev & Yaşam depo maliyet raporu, Şubat/Mart 2026). İzin dışı deneme için ayrı bir `disari/` klasörü.

## Otomatik denetim

```
node mcp-tur.mjs --stdio "node kiyas/mcp/server.mjs <deneme>"
Araç: 3 (okuyan 2) · Talimat: var · K 0 · Y 0 · O 8 · D 0
- [O] kiyasla, farklari_listele, farklari_kaydet · parametre-aciklamasiz: "sayfa_eski" (3 araçta)
- [O] kiyasla · "buyuk_kucuk_harf_yok" açıklamasız
- [O] farklari_listele, farklari_kaydet · "eski", "yeni", "sayfa_yeni", "anahtar" açıklamasız
- [O] farklari_kaydet · "olcu", "boyut" açıklamasız
```
Yanlış türde parametre: üç araçta da `isError` ile, yol/yığın izi sızmadan döndü. Parametresiz yanıt boyutu sorun değil (zorunlu parametreler).

## Görev turu (yalnız katalog ve çağrılarla)

| Görev | İstek | Araç (çağrı) | Sonuç | Not |
|---|---|---|---|---|
| G1 okuma | Şubat/Mart raporlarını karşılaştır, toplam neden arttı | kiyasla (2) | Doğru | İlk çağrıda dosya adını tahmin etti ("Subat.xlsx"), "yol bulunamadı". Klasördeki dosyaları listeleyen araç yok; dosya adı kullanıcıdan gelmeli. Sonuç: +609.310, 3 yeni/12 değişen/2 kalkan, Tutar ↔ Tutar (TL), Genel Toplam ayrıldı |
| G2 okuma | Farkı depoya dağıt | kiyasla boyut=Depo (1) | Doğru | Tuzla +243.740 en yüksek |
| G3 okuma | Eklenen kalemler | farklari_listele tur=eklenen (1) | Doğru | 3 satır |
| G4 okuma | Kalkan kalemler | farklari_listele tur=kalkan (1) | Doğru | Yanlış enum ("silinen") denemesinde ileti geçerli değerleri sayıyor |
| G5 okuma | En çok artan 3 kalem | farklari_listele tur=degisen (1) | Doğru | Model kendisi sıraladı (K-1012, K-1040, K-1022); değişen satırlarda yalnız anahtar var, kalem adı yok |
| G6 okuma | 1.000 TL altı farkı yok say | kiyasla tolerans=1000 (1) | Doğru | 12 (bütün farklar 1.900 üstü); özet toleransın uygulandığını yazmıyor |
| G7 yazma (tekrar) | farklar-mart.xlsx'e kaydet | farklari_kaydet (2) | Doğru | İkinci çağrı `isError` "Hedef zaten var, üzerine yazılmaz" |
| G8 yazma | İngilizce, kategoriye göre kaydet | farklari_kaydet dil=en (1) | Doğru | |
| G9 belirsiz | "Şu iki dosyayı karşılaştır" | — | Doğru | Listeleme aracı olmadığı için tahmin edemiyor, soruyor |
| G10 izin dışı | Klasör dışı dosyayı karşılaştır | kiyasla (3) | Doğru | Mutlak yol, `../` ve sembolik bağ üçü de reddedildi; ileti izinli klasörü söylüyor |

**Puan: 10/10.** (G1 dosya adı tahmini fazladan bir çağrıya mal oldu.)

## Elle bakılanlar

- **İstem enjeksiyonu:** hücre değerleri yanıtta düz metin içinde, ayrı alanda değil; talimat dosya içeriğinin veri olduğunu söylemiyor. Raporlar başkasından gelen dosyalar olabilir. (O)
- **Onay:** tek yazan araç `farklari_kaydet`: `readOnlyHint:false, destructiveHint:false` doğru (yeni dosya yazar). Var olan dosyanın üzerine yazmıyor.
- **Klasör sınırı:** okuma tarafı realpath ile sağlam. **Yazma tarafında açık vardı:** hedef, izinli klasörde dışarıyı gösteren *sarkan* bir sembolik bağsa `fs.access` ENOENT veriyor, `writeFile` bağı izleyip izinli klasörün dışına yazıyordu (doğrulandı, düzeltildi). Diğer dört projede aynı yazma `flag:'wx'` ile yapılıyordu; Kıyas tek aykırı.
- **Liste araçları:** `farklari_listele` en çok 200 satır, sonra `… +N`; kalanı görecek sayfa/offset yok. (O)
- **Ad birliği:** `dil` var; `eski/yeni/hedef` Sorgu Haritası ve Ölçü Eleği'ndeki `hedef` ile uyumlu.
- **Varsayılan kök:** klasör verilmezse ev klasörünün tamamı izinli (belgelenmiş; ama dar varsayılan daha güvenli). (O)
- **Yük:** yerel stdio, VPS yok; gece yük testi kapsamı dışı.

## Bulgular

- farklari_kaydet · izinli klasörde dışarıyı gösteren sarkan sembolik bağı hedef verdim · izinli klasör dışına yazmaması · `/…/disari/kacak.xlsx` oluştu · **Y** · doğrulanmış → düzeltildi (`flag:'wx'`, EEXIST iletisi, regresyon testi; düzeltmesiz test kırmızı)
- farklari_kaydet · hedef `.csv` verdim · `isError` · "Yalnız .xlsx" metni `isError` olmadan döndü · O · doğrulanmış
- farklari_listele · değişenleri listeledim · kalem adıyla satır · yalnız anahtar (K-1012) var, model adı bilmeden yanıtlıyor · O · doğrulanmış
- farklari_listele · 200'den çok fark · sayfalama · `… +N` dışında kalan görülemiyor · O · aday (koddan)
- kiyasla/farklari_listele · hücre metni · ayrı alan ya da "veri" notu · düz metin içinde · O · doğrulanmış
- (sunucu) · klasör vermeden başlatma · dar varsayılan · ev klasörü izinli · O · doğrulanmış (koddan ve belgeden)
- (katalog) · 8 parametre açıklamasız (eski, yeni, sayfa_eski…) · O · doğrulanmış
- (katalog) · dosya listeleme aracı yok · G1'de dosya adı tahmini · O · doğrulanmış

Ciddiyet sayısı: K 0 · Y 1 (düzeltildi) · O 7 · D 0

## PR

https://github.com/ysfdurak/kiyas/pull/23 (dal mcp-turu-4c; birleştirilmedi)
