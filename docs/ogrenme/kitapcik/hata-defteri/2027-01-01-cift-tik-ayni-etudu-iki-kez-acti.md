<!-- bolum: Arayüz -->
### Çift tık aynı etüdü iki kez açtı
**Etiket:** proje=video-zaman-etudu · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** Video İş Etüdü · Web/js/app.js create
**Ne oldu:** Aynı kodla iki etüt oluştu.
**Kök neden:** İş bitene kadar düğme açıktı.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** video-zaman-etudu#98: düğme iş süresince kapalı.
**Kural:** Kayıt açan her düğme testte çift tıklanır.
**Koruma:** video-zaman-etudu Web/tests/e2e_chrome.py
**Türdeş:** yok: eş zamanlı olmayan kayıt açan düğme kaynakta aramayla ayırt edilemiyor; çift tık öteki projelerin ekran testinde ortak hoyrat bölümünce denenir (`sablonlar/ekran-testleri/test_hoyrat.py`)
**Anahtar:** çift tık
