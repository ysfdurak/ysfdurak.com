<!-- bolum: Arayüz -->
### İvme: bekleme sıralamasında eşit öneriler rastgele yer değiştirdi
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-27 · ciddiyet=dusuk · bulan=ci-test · uygulanir=worker
**Nerede:** ivme-oneri-kaizen › `app/uygulama.tsx` › `sortValue`
**Ne oldu:** “En uzun bekleyen önce” sıralamasında aynı anda aşama değiştirmiş iki öneri, ekran her açıldığında farklı sırada çıkabiliyordu. Sayı ve içerik doğruydu.
**Kök neden:** Bekleme süresi her satırda ayrı `Date.now()` ile hesaplanıyordu; döngü sürerken saat bir milisaniye ilerleyince eşit satırlar eşit sayılmıyordu. Eşitlikte son ölçüt de yoktu.
**Nasıl yakalandı:** Yeni ekran karşılaştırma testi (`tests/ekran/arsiv_testi.py`) ana dalda bir kez kırmızı verdi; aynı kod PR'da yeşildi.
**Düzeltme:** Sıra doğrudan aşama tarihine, eşitse oluşturma tarihine ve numaraya göre.
**Kural:** Sıralama anahtarı o anki saati içermez ve eşitlikte tekil bir alanla (numara) biter. Ara sıra kırmızı veren test yeniden koşulup geçilmez, nedeni bulunur.
**Koruma:** ivme-oneri-kaizen › `tests/kor-test-saha.test.ts` (kaynakta satır başına saat hesabı kırmızı), `tests/ekran/arsiv_testi.py` (her PR).
**Türdeş:** İvme'nin öteki ekranları tarandı: başka sıralama anahtarı `Date.now()` kullanmıyor.
**Anahtar:** sıralama, Date.now, eşitlik, kararsız test, bekleme süresi, ivme
