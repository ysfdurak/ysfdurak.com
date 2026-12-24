<!-- bolum: Ürün ve iş mantığı -->
### Bölüm silindi deniyordu, ekran yenilenince geri geliyordu
**Etiket:** proje=destek-merkezi · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Destek › Tanımlar › Hiyerarşi (24 Aralık 2026)
**Ne oldu:** Hiyerarşi birimi silinince "silindi" yazıyor, sayfa yenilenince birim yerinde duruyordu.
**Kök neden:** Kayıt yalnız ekleme ve güncelleme yazıyordu; listeden çıkan satır için silme yolu yoktu.
**Nasıl yakalandı:** Kayıt yolu satır satır yeniden yazılırken her liste için ekle, değiştir, sil denenince.
**Düzeltme:** Silinen birim veritabanından da silinir.
**Kural:** Her liste için ekle, değiştir, sil ve ardından yeniden yükle denenir; ekrandaki hâl kanıt değildir.
**Koruma:** `destek-merkezi` tests/talep-ve-eszamanli.test.mjs.
**Türdeş:** Öteki projelerde bu gözle aranmadı.
**Anahtar:** silme, geri geldi, yeniden yükleme, hiyerarşi
