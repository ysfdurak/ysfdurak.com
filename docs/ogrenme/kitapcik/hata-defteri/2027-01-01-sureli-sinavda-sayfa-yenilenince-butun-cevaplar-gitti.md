<!-- bolum: Ürün ve iş mantığı -->
### Süreli sınavda sayfa yenilenince bütün cevaplar gitti
**Etiket:** proje=kesit-sql · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** kesit-sql `index.html` › EX, finishExam, finishCode
**Ne oldu:** F5 ya da telefonda sekmenin bellekten atılması sınav listesine döndürdü. İlk düzeltmede süresi dolan sınav yeniden açılınca ikinci kez sayılabiliyordu; yayına çıkmadan giderildi.
**Kök neden:** Süren sınav yalnız bellekteydi. Saklanan kopya da yalnız sayfa kapanırken siliniyordu, sınav bitince değil.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kesit-sql#118 ve kesit-sql#117: sınav sekmeye özel depoda saklanır, içerik değişmişse bırakılır; kopya bitişte silinir, motor beklenirken söylenir.
**Kural:** Süreli her iş yenilemeye dayanır; sekmeye özel iş sekmeye özel depoda durur. Bitiş işlevi kendi geçici kaydını siler.
**Koruma:** `kesit-sql/tests/sekme_sinav_test.py`
**Türdeş:** yok: süreli sınavı olan öteki iki eğitim projesi süren sınavı kayıtlı tutar (kod okundu): Kesit Python ana kayıtta, Kesit Power BI ayrı anahtarda
**Anahtar:** sınav, F5, yenileme, sessionStorage, süre, cevaplar gitti
