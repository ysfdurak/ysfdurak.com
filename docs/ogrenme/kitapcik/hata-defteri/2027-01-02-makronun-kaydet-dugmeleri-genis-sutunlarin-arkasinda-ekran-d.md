<!-- bolum: Arayüz -->
### Makronun kaydet düğmeleri geniş sütunların arkasında ekran dışındaydı
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2027-01-02 · ciddiyet=orta · bulan=claude · uygulanir=masaustu
**Nerede:** `makro/vba/MakroMerkez.bas` (Eşleştirme İncelemesi, Tablo Düzeni, Çalıştırma Geçmişi, Hesap İzleme, Çalışma Merkezi)
**Ne oldu:** "İnceledim, kaydet" düğmesi 1366 piksellik ekranda görünmüyordu; sayfa boş bir tablo gibi duruyor, onayın nasıl verileceği anlaşılmıyordu. Başlık satırı da çok yüksekti. Aynı yerleşim dört sayfada daha vardı; Çalışma Merkezi'nde kontrol sütunları genişletince üçüncü sıradaki düğmeler de sağa kayıyordu.
**Kök neden:** Düğme F4, G4, J5, K2 gibi hücreye konuyor, ardından soldaki sütunlar 24–65 karaktere genişletiliyordu. Gizli K1 hücresindeki uzun dosya yolu da metin kaydırma ve satır yüksekliği ayarına giriyordu.
**Nasıl yakalandı:** Makro 5.11.9 gerçek Excel'de dizüstü ekranında denenince. Kod denetimi düğmenin makrosuna ve çevirisine bakıyor, yerine bakmıyordu.
**Düzeltme:** Düğmeler tablonun üstünde soldan sıraya dizilir ve sütun genişliğine bağlı değildir. Gizli sütun satır yüksekliğini etkilemez. Makro 5.11.10, butce-sapmasi-rapor-otomasyonu #86. Yeni yerleşim gerçek Excel'de sürümden önce görülecek.
**Kural:** Sayfaya konan düğme, sütun genişliklerinden sonra ve soldan ölçüyle yerleştirilir. Gizli veri taşıyan sütun metin kaydırma ve satır yüksekliği ayarının dışında tutulur.
**Koruma:** `butce-sapmasi-rapor-otomasyonu/tools/vba_araclari.py` `button_place_checks` (sütuna bağlı ya da dördüncü sıradan sonraki düğmede durur) ve `butce-sapmasi-rapor-otomasyonu/tools/test_vba_araclari.py`, her PR'da.
**Türdeş:** Excel sayfasına düğme koyan kod arandı (`Buttons.Add`). destek-merkezi@fb0b57db84: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · ShiftFlow@d670d94b41: 0 dosya eşleşti · otopano@04d41ebeee: 0 dosya eşleşti
**Anahtar:** VBA, Excel makrosu, düğme yeri, ColumnWidth, AutoFit, gizli sütun, 1366 piksel, Bütçe Sapma
