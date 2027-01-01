<!-- bolum: Ürün ve iş mantığı -->
### Nabız: arıza türünü etiketin sorumlusu olmayan teknisyen seçiyor ve tür sonra düzeltilemiyor
**Etiket:** proje=nabiz · tarih=2026-12-29 · ciddiyet=orta · bulan=kor-test-saha · uygulanir=vps
**Nerede:** `web/app.js` › `etiketTurFormu`, `server/servis.js` › `etiketTur`
**Ne oldu:** Murat Kaya'ya atanmış "Sol çatalın ucunda eğilme" etiketine Emre Çelik arıza türü olarak "Akü soketi / kablosu hasarlı" seçti ve gönderdi. Üstlenme, atama ve kapatma ona kapalıyken tür seçimi açıktı. Gönderilen türü değiştirecek bir yer de yok.
**Kök neden:** Form yalnız role bakıyor, etiketin sorumlusuna bakmıyor. Sunucu, gönderim hata almadıysa tür değişikliğini reddediyor; yanlış seçim için geri dönüş düşünülmemiş.
**Nasıl yakalandı:** Kullanıcının kör testi (teknisyen rolü), istek kaydı.
**Düzeltme:** Henüz yok. Kör test sürerken programa yalnız acil düzeltme girer; sıradaki sürüme alınacak.
**Kural:** Bir kaydın sorumlusuna ayrılan işlemler tek bir yetki kuralından geçer; başka sisteme giden sınıflandırma yanlış seçildiğinde düzeltilebilir.
**Koruma:** yok: düzeltmeyle birlikte sorumlu olmayan teknisyenin tür isteğinin reddedildiğini deneyen test eklenecek.
**Türdeş:** Arıza Defteri'nde türün sonradan değişip değişmediği düzeltmeyle birlikte bakılacak.
**Anahtar:** Nabız, arıza türü, yetki, sorumlu, Pareto, geri dönüşsüz
