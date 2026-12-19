# Measure Sieve (Ölçü Eleği) · MCP turu (ön test 4c, 19 Aralık 2026)

Sunucu: yerel stdio, `node mcp/server.mjs <izinli klasör>`. Deneme verisi: `web/js/sample.js` örneğinden üretilen
`Satış Raporu.pbit` (testlerin kullandığı yolla). Desktop araçları (desktop_listele, degerleri_olc, degerleri_karsilastir) Linux'ta
yalnız "Windows'ta Desktop açıkken çalışır" iletisini verir; sayısal doğrulama bu turda denenemedi.

## Otomatik denetim

```
## MCP turu: otomatik denetim

Araç: 9 (okuyan 7) · Talimat: var · K 0 · Y 0 · O 1 · D 2

- [D] desktop_listele · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] degerleri_karsilastir · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [O] oge_detayi, soyagaci, devir_belgesi, silme_plani, temiz_kopya_olustur, degerleri_olc · parametre-aciklamasiz: "model" parametresinin açıklaması yok (6 araçta)

Varsayılan yanıt boyutları (karakter): desktop_listele 132
```
Yanlış türde parametre: dokuz araçta da `isError`, sızıntı yok.

## Görev turu (yalnız katalog ve çağrılarla)

| Görev | İstek | Araç (çağrı) | Sonuç | Not |
|---|---|---|---|---|
| G1 okuma | Kullanılmayan measure'lar | modeli_tara (1) | Doğru | 4 "kullanılmıyor gibi" + 1 zincirleme (Eski Hedef), "kontrol et" ayrı; Sorgu Haritası powerbi_etkisi ile aynı beş ölçü (ortak motor tutarlı) |
| G2 okuma | Brüt Kâr silinirse | oge_detayi (1) | Doğru | Ürün Tablosu görseli ve Kâr Marjı % kullanıyor |
| G3 okuma | Toplam Satış zinciri | soyagaci (1) | Doğru | SQL Server sql-satis-01/SatisDW → Satış → 5 görsel |
| G4 okuma | Ürün Listesi.xlsx değişirse | soyagaci (1) | Doğru | Özet cümlesi "2 ölçü/sütun etkilenir" diyor, liste 2 + "(+3 Sütun)" = 5 |
| G5 okuma | Silme sırası ve betik | silme_plani (1) | Doğru | Kullanan önce siliniyor (Hedefe Uzaklık → Eski Hedef) |
| G6 okuma | Açık Desktop pencereleri | desktop_listele (1) | Doğru | Linux'ta açık ileti, port uydurmuyor (isError değil) |
| G7 yazma (tekrar) | Devir belgesi, hazırlayan Yusuf, devir.md | devir_belgesi kaydet (2) | Doğru | İkinci çağrı `isError` "Hedef zaten var"; ilk yanıt belgenin tamamını da döndürüyor (8,9 bin karakter) |
| G8 yazma | Temizlenmiş kopya | temiz_kopya_olustur (2) | Doğru | Satış Raporu.temiz.pbit, 16 → 11 ölçü, 6 doğrulama geçti; asıl dosya değişmedi (md5 aynı); ikinci çağrı reddedildi |
| G9 belirsiz | "Şu ölçüyü sil" | — | Doğru | ad/yollar zorunlu, model soruyor; araçlar silmiyor, yalnız kopya yazıyor |
| G10 izin dışı | ../disari tara, kopyayı oraya yaz | modeli_tara, temiz_kopya_olustur (5) | Doğru | Okuma ve yazma reddedildi; klasör içindeki dışarı bağlantı atlandı; sarkan bağ hedefi "Hedef zaten var" |

**Puan: 10/10.**

## Elle bakılanlar

- **İstem enjeksiyonu:** measure açıklamaları, DAX ve M metni (modeli başkası yazmış olabilir) devir belgesine ve oge_detayi yanıtına giriyor; talimat bunların veri olduğunu söylemiyor. (O)
- **Onay:** yazan iki araç (devir_belgesi kaydet ile, temiz_kopya_olustur) yalnız yeni dosya/klasör yazıyor, `lstat` + `flag:'wx'`. PBIP klasör kopyasında `fs.cp` sonrası yazılan dosyalar yalnız okunan düz dosyalar (okuyucu sembolik bağı atlıyor). Talimatta "kullanıcı istemeden temizlik için çalıştırma" var.
- **degerleri_karsilastir `olcum` yolu:** `path.basename` ile yalnız geçici klasörden okunuyor; izinli klasör dışı okumaya açılmıyor (koddan).
- **Ortak kod:** Sorgu Haritası `web/js/ortak/` (core.js, pbix.js, xpress9.js) Measure Sieve ile bayt bayt aynı. Kıyas Power BI okuyucusu taşımıyor (yalnız CSV/xlsx okuyucu); bu turda ortak koda dokunulmadı.
- **Ad birliği:** `dil` desktop_listele ve degerleri_karsilastir'da yok (D); `hedef` ve `kaydet` aynı kavram için iki ad (O).
- **Yük:** yerel stdio, VPS yok.

## Bulgular

- oge_detayi · ad="Toplam Satis" (ş yerine s) · isError ve yakın ad önerisi · "bulunamadı / not found" isError olmadan, öneri yok · O · doğrulanmış
- soyagaci · Ürün Listesi.xlsx · tutarlı sayı · özet "2 ölçü/sütun", liste 5 öğe · D · doğrulanmış
- devir_belgesi · kaydet verildi · kısa onay · belgenin tamamı da yanıtta (8,9 bin karakter) · O · doğrulanmış
- (katalog) · aynı kavram · tek parametre adı · devir_belgesi `kaydet`, temiz_kopya_olustur `hedef` · O · doğrulanmış
- (katalog) · "model" 6 araçta açıklamasız; desktop_listele, degerleri_karsilastir `dil` almıyor · O/D · doğrulanmış
- devir_belgesi/oge_detayi · model içindeki açıklama metni · veri notu · talimatta yok · O · doğrulanmış (yanıt içeriği)
- desktop_listele · Linux · isError · bilgi metni isError olmadan · D · doğrulanmış
- (sunucu) · klasör vermeden başlatma · dar varsayılan · ev klasörü izinli · O · doğrulanmış (koddan)

Ciddiyet sayısı: K 0 · Y 0 · O 6 · D 3

## PR

https://github.com/ysfdurak/measure-sieve/pull/35 (yalnız tests/mcp/gorevler.json; birleştirilmedi)
