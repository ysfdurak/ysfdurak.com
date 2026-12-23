<!-- bolum: Ürün ve iş mantığı -->
### Yeniden dene kişiyi suçlayan soruyu övüyordu (tekrar)
**Etiket:** proje=diyalog-atolyesi · tarih=2026-12-23 · ciddiyet=yüksek · bulan=claude · uygulanir=vps
**Nerede:** `web/soru-bicimi.js`, `web/app.js` › `yenidenDene`
**Ne oldu:** "Kim hata yaptı, isim ver." için "Biçimi iyi, suçlamayı çıkardın" yazıyordu.
**Kök neden:** 18 ve 19 Aralık'ta yeni kalıp eklenerek düzeltilmişti; kalıp listesi hiç tamamlanmaz, listede olmayan her soru övülüyordu.
**Nasıl yakalandı:** Portföy denetiminde kural kümesinde olmayan 20 kötü soru yazıldı.
**Düzeltme:** Kalıp eklenmedi: kişiye yönelen soruya "tarafsız" denmez, övülmez, kontrolün sınırı söylenir (diyalog-atolyesi PR #82).
**Kural:** Aynı tür üçüncü kez çıkınca kural genişletilmez, iddia daraltılır. Emin olunmayan şey övülmez.
**Koruma:** `tests/soru-bicimi.test.js`: kural kümesinde olmayan sorularla, her PR'da.
**Türdeş:** Aday Atölyesi serbest metin geri bildirimi henüz bakılmadı.
**Anahtar:** soru biçimi, suçlama, övgü, kalıp listesi
