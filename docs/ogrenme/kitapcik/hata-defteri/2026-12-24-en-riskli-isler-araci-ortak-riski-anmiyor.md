<!-- bolum: Ürün ve iş mantığı -->
### "En riskli işler" aracı ortak riski anmıyor
**Etiket:** proje=termin-olasiligi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** termin-olasiligi `server/mcp.ts` en_riskli_isler (24 Aralık 2026)
**Ne oldu:** Termini kaydıran ortak risk varken araç yalnız işleri sıralıyordu.
**Kök neden:** Ortak risk alanı bitis_olasiligi özetinin içinde yazılmıştı; aynı soruyu cevaplayan ikinci araç güncellenmemişti.
**Nasıl yakalandı:** Denetimde web risk tablosu ile MCP yanıtı karşılaştırıldı.
**Düzeltme:** Alan ortak bir fonksiyona alındı, iki araç da aynı `ortakRiskler` listesini döner.
**Kural:** Hesaba yeni etken eklenince aynı soruyu cevaplayan bütün araçlar aynı fonksiyondan beslenir.
**Koruma:** tests/sunucu.test.ts (MCP: tatil, kaynak kısıtı ve ortak risk)
**Türdeş:** senaryo_dene ve is_tahmini_guncelle ayrıca incelenmedi.
**Anahtar:** MCP, ortak risk, sürüm eşitliği
