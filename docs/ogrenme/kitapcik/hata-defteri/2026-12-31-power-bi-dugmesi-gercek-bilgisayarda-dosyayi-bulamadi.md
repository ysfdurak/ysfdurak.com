<!-- bolum: Arayüz -->
### Düğme temiz Windows'ta geçti, gerçek bilgisayarda dosyayı bulamadı ve arkada açıldı
**Etiket:** proje=measure-sieve · tarih=2026-12-31 · ciddiyet=orta · bulan=claude · uygulanir=masaustu
**Nerede:** measure-sieve `desktop-dugmesi/measure-sieve.ps1` (Power BI Desktop'taki Dış Araçlar düğmesi).
**Ne oldu:** Kullanıcının bilgisayarında düğmeye basınca 15 saniyeden uzun süre ekranda hiçbir şey görünmedi, rapor dosyası bulunamayıp soruldu, sonuç penceresi Desktop'ın arkasında kaldı. Sonuç doğruydu.
**Kök neden:** CI raporu komut satırından açıyordu, yol da oradan bulunuyordu. Gerçek kullanıcı raporu Desktop'ın kendi listesinden açtı; o yol ne komut satırına ne Windows'un son dosyalarına düşer. CI ayrıca pencerenin açıldığına bakıyor, önde olup olmadığına bakmıyordu.
**Nasıl yakalandı:** Düğme birleştirilmeden önce kullanıcının bilgisayarında, WarehouseOps raporuyla denendi.
**Düzeltme:** measure-sieve#75: yol Desktop'ın kendi listesinden de okunuyor (User.zip, UserInterface/Settings.xml, FileHistory), bekleme penceresi hemen çıkıyor, sonuç öne getiriliyor. Aynı bilgisayarda yeniden denendi: soru sormadı, betik 5,5 saniyede bitti.
**Kural:** Başka bir programa eklenen parça, kullanıcının o programı açtığı her yoldan (çift tık, kendi listesi) denenir. Pencerenin açılması yetmez, önde olduğu da denetlenir.
**Koruma:** measure-sieve `desktop-dugmesi/test/windows-denemesi.ps1` (CI): Desktop'ın kendi listesinden yol okunmazsa ya da pencere öne gelmezse kırmızı; `desktop-dugmesi/test/birim.ps1` listenin biçimini sınar.
**Türdeş:** `git grep -lE "External Tools|FileHistory"`: yalnız measure-sieve'de dış araç düğmesi var. Öteki pencere açan parça SSMS paneli; o SSMS'in kendi penceresinde durur, dosya yolu aramaz.
**Anahtar:** Power BI Desktop, dış araç, son dosyalar, FileHistory, pencere önde, bekleme
