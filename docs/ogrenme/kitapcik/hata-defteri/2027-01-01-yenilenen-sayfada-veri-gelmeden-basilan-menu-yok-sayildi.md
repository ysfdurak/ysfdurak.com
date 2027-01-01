<!-- bolum: Arayüz -->
### Yenilenen sayfada veri gelmeden basılan menü yok sayıldı
**Etiket:** proje=ivme-oneri-kaizen · tarih=2027-01-01 · ciddiyet=orta · bulan=ci-test · uygulanir=vps,worker
**Nerede:** ivme-oneri-kaizen `app/use-back-button.ts`, `app/uygulama.tsx`
**Ne oldu:** Kişi sayfayı yenileyip hemen başka ekrana geçti; veriler gelince önceki ekrana geri atıldı.
**Kök neden:** Önceki ekranı geri açan kod, kişinin bu arada seçim yapıp yapmadığına bakmıyordu.
**Nasıl yakalandı:** Ara sıra kırmızı olan ekran testinde yanıt bekletilip hata kesin üretildi.
**Düzeltme:** ivme-oneri-kaizen#159: menüden seçim yapıldıysa önceki ekran geri açılmaz.
**Kural:** Geç gelen veriyle geri yüklenen durum, kişinin o arada yaptığı seçimi ezmez. Ara sıra kırmızı testte süre uzatılmaz, yanıt bekletilip hata kesin üretilir.
**Koruma:** `ivme-oneri-kaizen/tests/ekran/ilk_yukleme_test.py` (CI: ekran işi)
**Türdeş:** yok: son ekranı veri geldikten sonra geri açan kanca (`use-back-button`) yalnız İvme'de
**Anahtar:** yenileme, geri düğmesi, yarış, geç gelen veri, menü, kararsız test
