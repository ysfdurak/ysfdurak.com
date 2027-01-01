<!-- bolum: Arayüz -->
### Kopmuş seri ana ekranda sürüyor görünüyordu
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** `app.js` › seriVar
**Ne oldu:** 12 gün girmeyen kişiye "15 günlük serin var" yazdı.
**Kök neden:** Gösterim, son çalışma gününe bakmadan kayıtlı sayıyı yazıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ingilizce-ogrenme-atolyesi#78: son gün dün, bugün ya da dondurmayla kurtulan gün değilse 0 yazılır.
**Kural:** Zamana bağlı sayı gösterilirken güncelliği yeniden hesaplanır.
**Koruma:** `ingilizce-ogrenme-atolyesi/tests/iki_sekme_test.py` (CI)
**Türdeş:** yok: günlük seriyi kayıtlı sayıdan gösteren tek proje bu; Kesit SQL, Python ve Power BI seriyi her açılışta çalışılan günlerden yeniden sayar (`streak()` okundu), Kıvılcım da oynanan günlerden hesaplar
**Anahtar:** seri, gösterim, ara verme
