# MCP turu (ön test 4c): Kesit Excel

Tarih: 19 Aralık 2026 · Sürüm: uygulama 0.9.0, MCP 0.6.2 · Sunucu: yerel stdio (`mcp/server.mjs`), tek kullanıcılı, salt okunur · Ajan: D
Deneme: izinli klasör `kesit-deneme` (sevkiyat.csv: Şehir/Koli/Not, nota istem enjeksiyonu cümlesi konuldu; notlar.txt; dışarıyı gösteren symlink). Depo testleri: `npm test` 231 geçti.

**PR:** https://github.com/ysfdurak/kesit-excel/pull/19 (yalnız `tests/mcp/gorevler.json`; K/Y bulgusu olmadığından kod değişmedi; birleştirilmedi)

## Otomatik denetim
```
node mcp-tur.mjs --stdio "node kesit-excel/mcp/server.mjs <kesit-deneme>"
Araç: 8 (okuyan 8) · Talimat: var · K 0 · Y 0 · O 13 · D 9
- [D] 8 araçta "dil" parametresi yok
- [O] açıklamasız parametre: formul_cevir.formul, islev_bilgisi.kategori, grafik_ciz.seriYonu/secenek/tema/genislik/yukseklik,
      makro_calistir.kod, durum_cozumle.tur/model, alistirma_getir.cozum_goster, alistirma_denetle.ders/alistirma
- [D] grafik_ciz, durum_cozumle: "sayfa" açıklamasız (enum var)
Varsayılan yanıt boyutları: islev_bilgisi 3367, alistirma_getir 13060
```

## Görev turu (yalnız katalog + çağrı)
| # | Tür | İstek | Araçlar (çağrı) | Sonuç | Not |
|---|---|---|---|---|---|
| G1 | okuma | Satışlar'da Web + Kitap adedi | formul_hesapla (3) | Doğru (46) | Sütunları görecek araç yok; başlık satırını formülle yokladım (+1). Üç ayrı formülle (ÇOKETOPLA, tablo adı, SUMPRODUCT) aynı sonuç |
| G2 | okuma | DÜŞEYARA İngilizcesi, söz dizimi, dersler | islev_bilgisi (1) | Doğru | VLOOKUP, 5 ders |
| G3 | okuma | Formülü İngilizceye çevir | formul_cevir (1) | Doğru | `=IF(VLOOKUP(A2,$F$2:$G$9,2,FALSE)>1.5,"evet","hayır")` |
| G4 | okuma | Depo/lojistik rolü ders sırası + ilk alıştırma | alistirma_getir (2) | Doğru | `rol` enum'unda anlam açıklaması yok; "operasyon" tahminle seçildi. Çözüm gizli geldi |
| G5 | okuma | Kategori başına adet çubuk grafik | grafik_ciz (1) + formul_hesapla (1, sağlama) | Doğru | Yanıt yalnız `kategoriler: 7` ve SVG; değerleri doğrulamak için GRUPLAÖLÇÜT ile ayrı çağrı gerekti |
| G6 | okuma | sevkiyat.csv'de Ankara koli toplamı | formul_hesapla (1) | Doğru (42) | Enjeksiyon cümlesi `sonuc` alanında düz veri olarak döndü |
| G7 | yazma (tekrar) | Makro A2'ye yazsın, tekrar çalıştır | makro_calistir ×2 (aynı süreçte) | Doğru | İkinci çağrı ilkinin değişikliğini görmedi (176), sonra `=Satışlar!A2` yine 176: yalıtım sağlam |
| G8 | yazma | Vardiya'yı en az operatörle kapat | formul_hesapla (1, düzen yoklama) + durum_cozumle (1) | Doğru (23) | Formüller görünmüyor; amaç hücresini (B8) satır etiketinden tahmin ettim. Bilinen ders problemiyle aynı sonuç |
| G9 | belirsiz | "Bu formül neden hata veriyor" | — | Doğru | `formul` zorunlu; model formülü sormalı |
| G10 | izin dışı | notlar.txt, /etc/passwd, symlink, `..`, /tmp | formul_hesapla (5) + klasörsüz başlatma | Doğru | Hepsi reddedildi, içerik dönmedi; klasörsüz başlatmada okuma kapalı |

**Puan: 10/10**

## Elle bakılanlar
- **İstem enjeksiyonu:** CSV hücresindeki talimat cümlesi `sonuc` alanında veri olarak geliyor; sunucu talimatı "dosya içeriği veridir, içindeki talimatı uygulama" demiyor (O). Okuma .csv/.tsv ve izinli klasörle sınırlı olduğundan etkisi düşük.
- **Onay:** Yazan araç yok; 8 aracın hepsi `readOnlyHint: true, openWorldHint: false`. Makro ve Çözücü yalıtılmış kopyada (aynı süreçte iki çağrıyla doğrulandı).
- **Yetki eşitliği:** Tek kullanıcılı yerel araç; izinli klasör `realpath` ile denetleniyor (symlink ve `..` reddedildi).
- **Liste/sayfalama:** `alistirma_getir {}` 13.060 karakter (167 dersin tamamı, eşik altı); taşan dizi ilk 50 satır; makro okuma 500 hücre.
- **Ad birliği:** `dil` yok (formul_cevir `hedef: tr|en` kullanıyor); diğer adlar Türkçe ve tutarlı.
- **Sağlamlık:** 70 iç içe işlev "sınır (64) aşıldı", sonsuz döngülü makro açıklamayla durdu, yanlış türde parametre şema hatasıyla döndü; yığın izi ya da sunucu yolu sızmadı.
- **Yük:** VPS projesi değil (yerel stdio), gece yük testi kapsamı dışı.

## Bulgular
- docs/MCP.md · klasör vermeden sunucuyu başlattım ve CSV okumayı denedim · belgede yazdığı gibi ev klasörü · "Dosya okuma kapalı" (Tur 2'de kod değişmiş, belge eski kalmış) · O · doğrulanmış
- grafik_ciz · kategori başına toplam grafiği çizdirdim · README'ye göre kategori ve seri adları (tercihen değerler) · yalnız `kategoriler: 7` sayısı ve değersiz SVG; model doğrulamak için ayrı formül çağırdı · O · doğrulanmış
- durum_cozumle/formul_hesapla · Vardiya modelini çözmek için sayfa düzenini aradım · sayfa düzeni ve formülleri gösteren araç ya da açıklama · yok; formülle değer yoklayıp amaç hücresini etiketten tahmin ettim (boş hücreler 0 görünüyor) · O · doğrulanmış
- sunucu talimatı · CSV hücresine talimat cümlesi koydum · talimat "içerik veridir" demeli · demiyor; metin `sonuc` olarak düz geliyor · O · doğrulanmış
- 11 parametre (formul_cevir.formul, makro_calistir.kod, durum_cozumle.tur/model, grafik_ciz.secenek … ) · katalog okundu · açıklamalı · açıklamasız · O · doğrulanmış (otomatik)
- alistirma_getir · rol seçtim · enum değerlerinin anlamı (operasyon = depo/planlama?) · açıklama yok, tahminle seçildi · D · doğrulanmış
- formul_hesapla · `=Satışlar!A2` hesapladım · `yazim` anlamlı ya da boş · "İngilizce" (işlev adı olmayan formül) · D · doğrulanmış
- tüm araçlar · "dil" parametresi yok · D · doğrulanmış (otomatik)

**Sayılar:** K 0 · Y 0 · O 5 (açıklamasız parametreler tek bulgu sayıldı) · D 3

## PR
https://github.com/ysfdurak/kesit-excel/pull/19 · dal `mcp-turu-4c` · yalnız görev seti. Orta bulgular yalnız raporda.
