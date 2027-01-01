<!-- bolum: Ürün ve iş mantığı -->
### Başka sekmede silinen etüt söylenmeden geri geldi
**Etiket:** proje=video-zaman-etudu · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** Video İş Etüdü · Web/js/store.js saveChecked
**Ne oldu:** Ölçüm yapılınca silinmiş etüt yeniden yazıldı.
**Kök neden:** Kaydın depoda olmaması çakışma sayılmıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** video-zaman-etudu#98: silindiği söylenir: kapat ya da yeniden kaydet.
**Kural:** Sürüm denetiminde "kayıt yok" da bir çakışmadır.
**Koruma:** video-zaman-etudu Web/tests/e2e_chrome.py
**Türdeş:** yok: kaydı sürümüyle yazan öteki tek statik proje WDL; silinen planın geri gelmemesi orada "Aynı kayıt iki sekmede açıkken" kaydıyla düzeldi
**Anahtar:** silme, iki sekme
