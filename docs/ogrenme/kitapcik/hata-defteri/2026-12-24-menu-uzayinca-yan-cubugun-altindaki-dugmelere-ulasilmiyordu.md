<!-- bolum: Arayüz -->
### Menü uzayınca yan çubuğun altındaki düğmelere ulaşılmıyordu
**Etiket:** proje=destek-merkezi,pusula-is-takip,kivilcim-zihin-oyunlari · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Yan çubuk, kısa ekran (24 Aralık 2026)
**Ne oldu:** Destek'e bir menü maddesi eklenince dil düğmesi 720 piksel yükseklikte ekranın dışında kaldı; çubuk kaymıyordu. Pusula'da dil düğmesi, Kıvılcım'da "Karışımımı oluştur" zaten erişilmezdi.
**Kök neden:** Sabit konumlu çubuğa kaydırma verilmemişti; geniş ve yüksek ekranda görünmüyordu.
**Nasıl yakalandı:** Destek'in CI'daki tarayıcı testi düğmeye basamayınca; sonra türdeş tarama.
**Düzeltme:** Çubuk kendi içinde kayar.
**Kural:** Sabit konumlu her kutu taşınca kayar. Menüye madde eklenince ekran 1280×600'de de bakılır.
**Koruma:** `destek-merkezi` tests/yuk/test_senaryo.py (m17). Pusula ve Kıvılcım'da yalnız ölçüldü, kalıcı test yok.
**Türdeş:** Bütün depolarda sabit yan çubuk arandı: üçünden başka yok.
**Anahtar:** sidebar, overflow, 1280x600, dil düğmesi
