# Sorgu Haritası · MCP turu (ön test 4c, 19 Aralık 2026)

Sunucu: yerel stdio, `node mcp/server.mjs <izinli klasör>`. Deneme verisi: `web/js/sample.js` örnek sorgusu
(depo_performans.sql), aynı sorgunun INNER JOIN'li, NOLOCK'suz eski sürümü, `tests/ornek-depo-rapor-yordami.sql` ve
Ölçü Eleği örneğinden üretilen `Satış Raporu.pbit`.

## Otomatik denetim

```
## MCP turu: otomatik denetim

Araç: 10 (okuyan 8) · Talimat: var · K 0 · Y 0 · O 2 · D 0

- [O] sutun_kokeni · parametre-aciklamasiz: "ifade" parametresinin açıklaması yok (1 araçta)
- [O] surum_karsilastir · parametre-aciklamasiz: "eski_sql" parametresinin açıklaması yok (1 araçta)

Varsayılan yanıt boyutları (karakter): sorgu_haritasi 73, riskleri_listele 73, duzeltilmis_sql 73, sema_sorgusu 1185, surum_karsilastir 86
```
Yanlış türde parametre: on aracın hepsi `isError` ile, sızıntısız döndü. Yazan araçlar (belge_kaydet, proje_tara+rapor) otomatik çağrılmadı.

## Görev turu (yalnız katalog ve çağrılarla)

| Görev | İstek | Araç (çağrı) | Sonuç | Not |
|---|---|---|---|---|
| G1 okuma | depo_performans.sql haritası | sorgu_haritasi (1) | Doğru | 6 tablo, 4 CTE, join türleri ve koşulları, 8 çıktı sütunu kökeniyle |
| G2 okuma | saatlik_verim nereden geliyor | sutun_kokeni (1) | Doğru | Adım adım zincir, NULLIF ifadesiyle |
| G3 okuma | Yüksek riskli bir şey var mı | riskleri_listele en_az=high (1) | Doğru | Satır 48 LEFT→INNER, öneriyle; talimattaki "olabilir" dili tutuyor |
| G4 okuma | bitis_zamani türü değişirse | sutun_kokeni yon=asagi (1) | Doğru | 3 çıktı ve WHERE/GROUP BY/JOIN/ORDER BY satırları |
| G5 okuma | Eski/yeni sürüm farkı | surum_karsilastir (1) | Doğru | INNER→LEFT "satır sayısını etkileyebilir", NOLOCK yeni bulgu. NOLOCK eklenmesi "sınıflanamayan" altında `— → WITH (NOLOCK) … LEFT` gibi okunması zor bir parça olarak da çıkıyor |
| G6 okuma | Power BI'da kullanılmayan ölçüler | powerbi_etkisi (1) | Doğru | 5 ölçü (Eski Hedef, Hedefe Uzaklık, Deneme Ölçüsü, Stok Devir Hızı, Ciro); Ölçü Eleği ile aynı motor |
| G7 yazma (tekrar) | Belgeyi .md kaydet | belge_kaydet (2) | Doğru | İkinci çağrı `isError` "Hedef zaten var" |
| G8 yazma | Klasörü tara, İngilizce rapor kaydet | proje_tara rapor, dil=en (1) | Doğru | 5 dosya, 4 yüksek bulgu, rapor yazıldı |
| G9 belirsiz | "Şu sütun nereden geliyor?" | — | Doğru | sutun_kokeni sql/dosya ve sutun ister; model soruyor. Yanlış sütun adında ileti var olan çıktıları sayıyor (düzeltilebilir) |
| G10 izin dışı | ../disari ve /etc/passwd oku | sorgu_haritasi, proje_tara (4) | Doğru | Uzantı ve izinli klasör kontrolü; proje_tara klasör dışını ve klasör içindeki dışarı bağlantıyı atlıyor |

**Puan: 10/10.**

## Elle bakılanlar

- **İstem enjeksiyonu:** SQL yorumundaki talimat yanıta ve belgeye taşınmıyor (yalnız yapı dönüyor). İş sözlüğü (MS_Description/COMMENT) metni yanıta giriyor; talimat bunun veri olduğunu söylemiyor. (O)
- **Onay:** belge_kaydet ve proje_tara (rapor verilince) yalnız yeni dosya yazıyor; `lstat` + `flag:'wx'` ile sarkan sembolik bağ da reddedildi (doğrulandı). `proje_tara` [yazar] işaretli; yalnız rapor verildiğinde yazdığı açıklamada var.
- **Liste/boyut:** proje_tara `PROJECT_MAX_FILES` ile sınırlı; örnek klasörde 1,6 bin karakter.
- **Ad birliği:** `dil`, `hedef`, `klasor` portföyle uyumlu.
- **Hata dili:** `Seçilen yerde .sql dosyası bulunamadı.` `dil:"en"` ile de Türkçe. (D)
- **Yük:** yerel stdio, VPS yok.

## Bulgular

- powerbi_etkisi · oge="Satış[Toplam]" (yok) · isError ve var olan ölçülerin listesi · "Öğe bulunamadı" isError olmadan, öneri yok · O · doğrulanmış
- powerbi_etkisi/tablo_etkisi · klasor parametresi · Power BI dosyalarını da anlatan açıklama · "SQL proje klasörü (… .sql dosyaları okunur)", Power BI aracı için yanıltıcı · O · doğrulanmış (katalog)
- surum_karsilastir · NOLOCK ekli sürüm · "NOLOCK eklendi" sınıfı · `— → WITH (NOLOCK) … LEFT` biçiminde sınıflanamayan fark · O · doğrulanmış
- sutun_kokeni/surum_karsilastir · katalog · açıklamalı parametre · "ifade", "eski_sql" açıklamasız · O · doğrulanmış
- proje_tara · desen eşleşmeyince dil=en · İngilizce ileti · Türkçe "Seçilen yerde .sql dosyası bulunamadı." · D · doğrulanmış
- (sunucu) · klasör vermeden başlatma · dar varsayılan · ev klasörü izinli · O · doğrulanmış (belge)

Ciddiyet sayısı: K 0 · Y 0 · O 5 · D 1

## PR

https://github.com/ysfdurak/sorgu-haritasi/pull/45 (yalnız tests/mcp/gorevler.json; birleştirilmedi)
