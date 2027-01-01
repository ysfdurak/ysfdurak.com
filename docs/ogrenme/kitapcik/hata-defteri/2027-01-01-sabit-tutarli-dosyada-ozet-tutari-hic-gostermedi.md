<!-- bolum: Ürün ve iş mantığı -->
### Sabit tutarlı dosyada özet tutarı hiç göstermedi
**Etiket:** proje=otopano · tarih=2027-01-01 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=statik,masaustu
**Nerede:** Otopano · html/src/ozet.js, Otooz.vba
**Ne oldu:** Kira listesinde toplam yerine yalnız kayıt sayısı çıktı, nedeni yazmadı.
**Kök neden:** Ölçü seçimi en az iki farklı değer istiyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** otopano#43: başka ölçü yoksa adı ölçü olan sabit sütun ana sayı olur.
**Kural:** "Değişmiyor" grafik için engeldir, toplam için değildir.
**Koruma:** otopano `otopano/html/test/soru.js` ve eklentiyle ortak anlam_kira.csv örneği
**Türdeş:** yok: dosyadan ana sayıyı kendisi seçen özet yalnız Otopano'da (web ve eklenti ikisi de düzeltildi); öteki projelerde ölçü sütununu kullanıcı ya da şablon belirler
**Anahtar:** sabit sütun, kira, ana sayı
