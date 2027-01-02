<!-- bolum: Ürün ve iş mantığı -->
### Tek ağır sorgu bütün karşılaştırmanın süresini yedi
**Etiket:** proje=measure-sieve · tarih=2027-01-02 · ciddiyet=orta · bulan=ci-test · uygulanir=claude-ortami
**Nerede:** `desktop-dugmesi/measure-sieve.ps1` (`Remove-Tried`)
**Ne oldu:** Yayından önce yakalandı (1.13.0). Silmeden önceki karşılaştırma bir raporda 55 sorgunun yalnız 5'ini çalıştırabildi, kalan 50'sine süre yetmedi. Test yine yeşildi, çünkü çalışan 5 sorgu aynı sonucu vermişti.
**Kök neden:** Toplam süre tek kuyruktan harcanıyordu. Hiç bitmeyen bir görselin süzgeçli hâli 30 saniye bekledi, ardından süzgeçsizi de 30 saniye bekledi; 60 saniyelik pay orada bitti.
**Nasıl yakalandı:** Yeşil koşunun sayıları önceki koşuyla karşılaştırılınca ("aynı 55" iken "aynı 5").
**Düzeltme:** Bütün sorgular önce 6 saniyeyle dener; süreye sığmayan kuyruğun sonuna gider ve kalan zamanda 30 saniyeyle yeniden denenir. Süreye takılan sorgunun süzgeçsizi denenmez.
**Kural:** Toplam süre payı olan işte tek öğe payın tamamını harcayamaz: önce kısa süreyle hepsi, sonra yavaşlar. Yeşil sonuçta kaç öğenin gerçekten denendiğine bakılır.
**Koruma:** measure-sieve deposunun "Power BI Desktop düğmesi" iş akışı: `agir-sil.ps1` süreye sığmayan sorguların çalışanlardan fazla olmasını hata sayar.
**Türdeş:** Görsel süreleri ve ölçü sınamaları sorguyu tek tek, kendi sınırıyla çalıştırır; ortak pay yok.
**Anahtar:** zaman aşımı, süre payı, kuyruk, yeşil ama eksik, Measure Sieve
