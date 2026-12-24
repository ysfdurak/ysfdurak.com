<!-- bolum: Arayüz -->
### İlk ders, Python bilmeyen kişiden tablo indirip satır saymasını istiyordu
**Etiket:** proje=kesit-istatistik · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-istatistik, `docs/v10-alistirma.js` (`panel`), temel düzeydeki 12 ders (24 Aralık 2026)
**Ne oldu:** "orders satır sayısı" gibi görevler ilk derste zorunlu iş gibi duruyordu; tabloya bakacak yer yoktu, telefonda yapılamıyordu. Ana sayfa "Python bilmeden temel yolu tamamlayabilirsin" diyordu.
**Kök neden:** Panel 120 derse aynı biçimde eklenmişti; dersin düzeyi hesaba katılmamıştı.
**Nasıl yakalandı:** İlk kez gelen kullanıcı gözüyle ilk ders açıldı.
**Düzeltme:** Temel derslerde panel kapalı, başlığı "İstersen: kendi bilgisayarında…", altında "dersi bitirmek için gerekmez". Başlanmış görev varsa açık gelir. Öteki derslerde metin "kendi bilgisayarında hesapla" diyor.
**Kural:** Dışarıda araç isteyen iş, istediği aracı başlığında söyler; giriş düzeyinde isteğe bağlıdır.
**Koruma:** kesit-istatistik `tests/tarayici_on_test.py`
**Türdeş:** kesit-excel ve kesit-powerbi'da görevler tarayıcıda çözülüyor (kod okundu). kesit-sql, kesit-python bakılmadı.
**Anahtar:** ilk ders, ön koşul, isteğe bağlı, telefon
