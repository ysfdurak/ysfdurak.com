<!-- bolum: Ürün ve iş mantığı -->
### İçerik denetimi CI'da koşmuyordu; koşunca makineyi kapattı
**Etiket:** proje=kesit-python · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-python · `tools/verify.py` › `check_code` (24 Aralık 2026)
**Ne oldu:** `DURUM.md` denetimin CI'da olduğunu yazıyordu, değildi. CI'ya bağlanınca dört parçadan biri iki kez "shutdown signal" ile öldü, hata iletisi yoktu.
**Kök neden:** "Sonsuz döngüyü düzelt" görevinin (`bank#b-030`) hazır kodu listeye durmadan ekliyor. Betik hazır kodu da koşuyor ve 180 saniye bekliyordu; bellek yerelde 60 saniyede 2,1 GB'a çıktı.
**Nasıl yakalandı:** Aynı parçayı yerelde her öğenin belleğini ölçerek koşup.
**Düzeltme:** Hazır kod en çok 10 saniye ya da çözümün 4 katı kadar koşar; bitmezse geçmemiş sayılır.
**Kural:** Bilerek hatalı kodu koşan denetim kısa süreyle sınırlanır. İletisiz ölen CI işinde önce belleğe bakılır.
**Koruma:** `kesit-python/.github/workflows/icerik-denetimi.yml` (`bank#b-030` "verify 2/4" parçasında)
**Türdeş:** `tools/sinir.py` kaydırılmış kodu en az 5 saniye, çözümün 5 katıyla sınırlıyor. `tools/pyodide_verify.mjs` hazır kodu koşmuyor.
**Anahtar:** CI, shutdown signal, bellek, sonsuz döngü, exit 143
