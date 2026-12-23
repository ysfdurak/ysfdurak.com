<!-- bolum: Ürün ve iş mantığı -->
### MCP aracı yanlış yazılan alanı sessizce yok sayıyordu (tekrar)
**Etiket:** proje=tesvik-laboratuvari,kiyas,measure-sieve,sentetik-veri-atolyesi,sirdas,sorgu-haritasi,kesit-excel,pusula-is-takip,ariza-defteri,nabiz,kalkan,zimmet,diyalog-atolyesi,termin-olasiligi,ivme-oneri-kaizen,emanet,nabiz-analiz · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** 17 projenin MCP aracı (24 Aralık 2026)
**Ne oldu:** Araca tanınmayan alan gönderilince alan atılıyor, araç varsayılan ayarla çalışıp başarılı görünüyordu: yanlış yazılan süzgeç yerine bütün liste dönüyordu. Altı yerel MCP'de 42 aracın 42'si susuyordu.
**Kök neden:** Şema kütüphanesi tanınmayan alanı varsayılan olarak siler. Aynı hata B paketinde Teşvik'te bulunup yalnız orada düzeltilmişti.
**Nasıl yakalandı:** Her araca bilerek yanlış alan gönderen deneme (denetimin "MCP turu eksik mi" sorusundan sonra).
**Düzeltme:** Girdi şemaları katı; hata, tanınmayan alanı ve geçerli alanları söyler. Python sunucularında argüman modeli sıkılaştırıldı, şablon da düzeltildi.
**Kural:** Yok sayılan girdi başarılı yanıt vermez: araç ya uygular ya da "bu alanı tanımıyorum" der. Bir MCP'de bulunan hata aynı gün bütün MCP'lerde denenir.
**Koruma:** `araclar/guvenlik/tara.py` → `mcp-kati-girdi` (haftalık, bütün depolar); her depoda bütün araçlara yanlış alan gönderen test.
**Türdeş:** Warehouse Decision Lab zaten reddediyordu. Teşvik yalnız iç şemalarda katıydı; aracın üst düzeyini yeni tarama kuralı buldu ve aynı gün düzeltildi.
**Anahtar:** MCP, tanınmayan alan, strictObject, süzgeç, additionalProperties
