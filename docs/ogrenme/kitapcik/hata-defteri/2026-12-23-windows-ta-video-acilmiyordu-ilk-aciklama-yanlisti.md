<!-- bolum: Arayüz -->
### Windows'ta video açılmıyordu: ilk açıklama yanlıştı
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=masaustu
**Nerede:** Video İş Etüdü 2.7.2 Windows, `Desktop/MainWindow.Measure.cs` (23 Aralık 2026)
**Ne oldu:** 22 Aralık'ta "ekran kartı çizemiyor" denip yazılımsal çizim eklenmişti (#67). Düzeltilen paket aynı bilgisayarda gerçek bir kaldırma videosunu yine açmadı: program "Video açılıyor…" yazısında kaldı, ne açıldı ne açılamadı dedi.
**Kök neden:** Program Windows Media Player'a dayanan MediaElement kullanıyordu. Bu bilgisayarda Media Player'ın ilk kurulumu hiç tamamlanmamıştı; oynatıcı `0xC00D109B` (codec bulunamadı) verdi ya da hiç olay göndermedi. Süre sınırı da yoktu. İlk açıklama denenmeden doğru sayıldı.
**Nasıl yakalandı:** Kullanıcının bilgisayarında SAFELIFT veri setinin iki gerçek kaldırma videosuyla; Media Player açılınca ilk kurulum penceresi çıktı.
**Düzeltme:** Video, Windows 10/11 ile gelen WebView2 ile oynatılır, yedek yol MediaElement, iki yolda da 12 saniye sınırı var. Adım kareleri de aynı yoldan alınır. Düzeltilmiş paket aynı bilgisayarda TR ve EN denendi, video açıldı ve ölçüldü (video-zaman-etudu #69).
**Kural:** Bir bilgisayara özgü hatada düzeltme, hatanın görüldüğü bilgisayarda denenmeden neden kesinleşmiş sayılmaz. Dışarıdan olay bekleyen her açılışın süre sınırı olur.
**Koruma:** `video-zaman-etudu/Desktop/SelfTest.cs` › `TestPlayer`: konum, hız, duraklatma, bozuk dosyada ileti, sağlam dosyaya dönüş, karelerin siyah olmaması; Windows CI'da iki dilde. Media Player'ı kurulmamış bilgisayar CI'da kurulamıyor; o koşul yalnız gerçek bilgisayarda denenir.
**Türdeş:** Yerel kopyası olan 14 depoda MediaElement kullanan başka proje yok (Duruş Electron, tarayıcı sürümleri kendi oynatıcısını kullanır).
**Anahtar:** video açılmıyor, MediaElement, WebView2, Windows Media Player, 0xC00D109B, siyah ekran, codec
