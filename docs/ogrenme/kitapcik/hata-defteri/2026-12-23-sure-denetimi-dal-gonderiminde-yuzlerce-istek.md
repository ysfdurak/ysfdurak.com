<!-- bolum: Sunucu, yük ve yayın -->
### Süre denetimi her dal gönderiminde yüzlerce GitHub isteği atıyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-23 · ciddiyet=orta · bulan=ci-test · uygulanir=hepsi
**Nerede:** `araclar/portfoy/sure.py`, `guvenlik-taramasi.yml` (23 Aralık 2026)
**Ne oldu:** Site PR'ında üç CodeQL işi "API rate limit exceeded" ile düştü, birleştirme durdu. Hata önce geçici sanıldı, ikinci denemede de tekrarladı.
**Kök neden:** Bir gün önce eklenen süre denetimi, bütün depolarda her iş akışının son dört koşusunu tek tek soruyordu. Haftalık denetim, tarama dosyalarına dokunan her dal gönderiminde de koşuyordu. Depodaki bütün iş akışları saatlik 1.000 isteği paylaşır; aynı gün defter denetimi de bu hakkın büyük kısmını harcıyordu (ayrı kayıt).
**Nasıl yakalandı:** Aynı hata ikinci kez çıkınca istekleri kimin harcadığına bakıldı.
**Düzeltme:** Denetim dal gönderiminde koşmaz; son koşusu 10 dakikayı bulmayan iş akışının işleri sorulmaz.
**Kural:** GitHub API'sini döngüyle çağıran betiğin istek sayısı ölçülür; dal gönderiminde koşan işe bütün depoları gezen denetim konmaz. "Geçici" denen hata ikinci kez çıkarsa geçici değildir.
**Koruma:** `araclar/portfoy/test_sure.py` › `test_kisa_is_akisinin_isleri_sorulmaz`, her PR'da.
**Türdeş:** Koşuları tek tek soran öbür betik `araclar/istatistik/arsiv.py`; yalnız istatistik arşivi için koşuyor, dal gönderiminde çağrılmıyor.
**Anahtar:** rate limit, GITHUB_TOKEN, CodeQL, istek sayısı
