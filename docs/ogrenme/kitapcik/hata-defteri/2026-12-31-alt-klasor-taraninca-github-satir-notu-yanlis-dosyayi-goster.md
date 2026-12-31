<!-- bolum: Ürün ve iş mantığı -->
### Alt klasör taranınca GitHub satır notu yanlış dosyayı gösteriyordu
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-31 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi `mcp/cli.mjs`
**Ne oldu:** Komut `sql` klasörüyle çalıştırılınca GitHub'a verilen satır notu dosyayı o klasöre göre yazıyordu (`a.sql`). GitHub yolu depo köküne göre aradığı için not PR'da ilgili satırda görünmüyordu. Belgede "satırda görünür" yazıyordu.
**Kök neden:** Rapor için kısaltılan ad, GitHub notunda da kullanıldı. Test yalnız notun yazıldığına bakıyordu, yolun doğruluğuna değil.
**Nasıl yakalandı:** SARIF çıktısı eklenirken yol yeniden okundu.
**Düzeltme:** Not ve SARIF, çalışma klasörüne göre yol yazar; ad `:` ve `,` için kaçışlanır.
**Kural:** Başka bir sisteme verilen dosya yolu, o sistemin kök saydığı klasöre göre denenir.
**Koruma:** sorgu-haritasi `tests/cli.test.mjs` ("GitHub satır notu ve SARIF") ve `test.yml` → `eylem` işi: eylem gerçek GitHub'da alt klasörle koşar, dosya yolu denetlenir
**Türdeş:** 36 depoda `::error file=` arandı: yalnız sorgu-haritasi yazıyor. measure-sieve'in yeni komut satırı baştan doğru yazıldı ve aynı `eylem` işiyle denetleniyor.
**Anahtar:** GitHub Actions, satır notu, annotation, SARIF, göreli yol
