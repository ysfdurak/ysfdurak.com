<!-- bolum: Ürün ve iş mantığı -->
### Gereksiz yeniden hesap rastgele sayıları değiştirip yanlış alarm verdi
**Etiket:** proje=measure-sieve · tarih=2027-01-02 · ciddiyet=dusuk · bulan=ci-test · uygulanir=claude-ortami
**Nerede:** `desktop-dugmesi/measure-sieve.ps1` (`Remove-Tried`)
**Ne oldu:** Yayından önce yakalandı (1.13.0). Kullanılmayan bir tablo silinirken dört haritanın sayısı değişmiş göründü ve silme iptal edildi. İlk bakışta "kullanılmıyor" kararı yanlış sanıldı.
**Kök neden:** Tablo silinince tedbir olarak bütün model yeniden hesaplatılıyordu. Raporda `RANDBETWEEN` ile dolan hesaplanmış tablo ve sütun vardı; yeniden hesap onlara yeni sayı verdi. Fark silmeden değil, ölçenin kendi işleminden doğdu.
**Nasıl yakalandı:** Sekiz ağır raporda silme sınaması; değişen sayıların kaynağı modelde aranınca.
**Düzeltme:** Yeniden hesap yalnız silmeyle birlikte ilişki de gittiyse istenir.
**Kural:** Önce-sonra karşılaştırmasında ölçülen işlem dışında hiçbir şey değiştirilmez. Fark çıkınca kararı suçlamadan önce ölçümün kendisinin neyi değiştirdiğine bakılır.
**Koruma:** measure-sieve deposunun "Power BI Desktop düğmesi" iş akışı: `zor-raporlar.ps1` içindeki "Power BI Visuals" raporu rastgele sayı taşır ve silmenin kesinleşmesi beklenir.
**Türdeş:** Sorgunun kendisi rastgele ya da şimdiki zamana bağlıysa silinmemiş model ikinci kez sorulur, orada da değişen sonuç fark sayılmaz. İlişkisi olan tablo silinirken yeniden hesap sürdüğü için aynı yanlış alarm o durumda çıkabilir; sonuç yalnız silmenin iptalidir.
**Anahtar:** RANDBETWEEN, Calculate, yanlış alarm, önce-sonra karşılaştırma, Measure Sieve
