<!-- bolum: Ürün ve iş mantığı -->
### Eski ayar dosyasındaki yanlış anahtar yeni sürümde uyarısız çalıştı
**Etiket:** proje=kiyas · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kiyas `web/js/core.js` `compare`
**Ne oldu:** 0.6.2'nin yazdığı "Sipariş No + Durum" anahtarı 0.7.0'da aynen kullanıldı; durumu değişen kalem "kalktı + eklendi" göründü (65 + 65 satır, doğrusu 0). Net fark doğru olduğu için toplamdan anlaşılmıyordu.
**Kök neden:** Anahtar önerisi düzeltilirken eski önerinin kaydedildiği dosya düşünülmedi; kayıtlı anahtarda öneri hiç hesaplanmıyordu.
**Nasıl yakalandı:** Sürüm paketi denemesinde eski sürümün dosyası yeni sürüme yüklendi.
**Düzeltme:** kiyas #57 (0.7.0): öneri belirgin iyiyse sonucun üstünde, Excel'de ve MCP'de söylenir; anahtar kendiliğinden değişmez.
**Kural:** Bir öneri kuralı değişince, eski önerinin kaydedildiği dosyayla da denenir.
**Koruma:** `tests/kayitli-anahtar.test.mjs`, `tests/arayuz_test.py`, `tests/mcp.test.mjs` (CI). ortak: yok: karar bu ürünün anahtar kuralına özgü.
**Denetimin bulduğu:** İlk uyarı neyin yanlış olduğunu söylemiyordu, MCP'nin liste ve kaydet yanıtlarında yoktu ve "sipariş × durum" özetinde doğru anahtarı sorguluyordu (600'de 16); üçü de düzeltildi. Rafı değişen mal 0.7.0'da "yeri değişti" görünür.
**Türdeş:** Sırdaş şablonları ve Teşvik tarifleri bu gözle bakılmadı.
**Anahtar:** keyBetter, ayar dosyası, anahtar, öneri, eski sürüm
