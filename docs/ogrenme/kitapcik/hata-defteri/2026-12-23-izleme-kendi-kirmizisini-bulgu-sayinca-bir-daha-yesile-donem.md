<!-- bolum: Sunucu, yük ve yayın -->
### İzleme kendi kırmızısını bulgu sayınca bir daha yeşile dönemedi
**Etiket:** proje=ysfdurak.com · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** `scripts/is-izleme.mjs`, `.github/workflows/is-izleme.yml` (23 Aralık 2026)
**Ne oldu:** Zamanlanmış iş izleme günlerce kırmızı bitti. Bulduğu gerçek sorunlar giderildikten sonra da tek bulgusu kendisiydi: "son 3 çalışmanın hepsi başarısız". Sürekli kırmızı bir uyarı, yeni bir sorun çıktığında fark edilmezdi.
**Kök neden:** İzleme, bulgu varken bilerek hata koduyla biter. "Üst üste 3 başarısız" kuralı izlemenin kendisine de uygulanıyordu; üç kırmızı koşudan sonra kural kendi sonucunu besleyen bir döngüye girdi.
**Nasıl yakalandı:** Kullanıcı "tüm işler bitti mi" diye sorunca ana daldaki son koşulara bakıldı.
**Düzeltme:** Kural izlemenin kendi iş akışını atlıyor (`ustUsteSorunu`).
**Kural:** Bulgu varken kırmızı biten bir denetim, kendi geçmiş sonucunu bulgu olarak saymaz.
**Koruma:** `scripts/is-izleme.test.mjs` › "izleme kendi kırmızı geçmişini bulgu saymaz", her PR'da; dosya adı değişirse de kırmızı olur.
**Türdeş:** Depoda koşu sonucuna bakan öteki betikler (`sure.py`, `tara.py`, `guncelle.py`, `yapilacaklar-esitle.mjs`, `arsiv.py`) arandı; üst üste başarısız kuralı yalnız bu betikte var.
**Anahtar:** is-izleme, üst üste başarısız, kendini besleyen uyarı, durdu issue, öz başvuru
