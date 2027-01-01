<!-- bolum: Belge ve içerik doğruluğu -->
### SQL Atölyesi tekrar ekranı kuralı kodun yaptığından farklı yazıyordu
**Etiket:** proje=ortak · tarih=2027-01-01 · ciddiyet=dusuk · bulan=hoyrat-test · uygulanir=statik
**Nerede:** gizli sql-atolyesi deposunda Tekrar ekranı
**Ne oldu:** "1, 3, 7, 21 ve 60 gün" yazıyordu; ilk doğru cevap 3 gün sonraya gidiyordu.
**Kök neden:** 1 gün basamağı yalnız yanlış ya da ipuçlu soruda kullanılıyor, metin bunu ayırmıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** sql-atolyesi#6: metin "3, 7, 21 ve 60 gün; zorlandıkların ertesi gün" oldu.
**Kural:** Ekranda yazan kural kodla birlikte değişir; metin yazılırken kod bir örnekle çalıştırılır.
**Koruma:** otomatikleşmiyor: tek açıklama cümlesi, kuralın kendisi testli
**Türdeş:** yok: bu aralıkları yazan tek ekran; öteki eğitim projelerinin tekrar kuralı ayrı koddur
**Anahtar:** aralıklı tekrar, 3 7 21 60, ekran metni
