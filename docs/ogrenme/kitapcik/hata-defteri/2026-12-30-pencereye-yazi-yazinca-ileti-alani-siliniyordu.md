<!-- bolum: Arayüz -->
### Pencereye yazı yazınca ileti alanı siliniyor, "Dosyaları tara" düğmesi çalışmıyordu
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2026-12-30 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=hepsi
**Nerede:** butce-sapmasi-rapor-otomasyonu · `python/web/app.js` (`#modalBody [role=alert]`), `python/web/tanimlar.js` `scanCompany`
**Ne oldu:** "Yeni şirket tanıt" penceresinde klasör adresini elle yazan kullanıcı "Dosyaları tara"ya basınca "Cannot set properties of null" görüyordu; tarama başlamıyordu. "Gözat" ile seçen etkilenmiyordu.
**Kök neden:** Eski hata bildirimini temizleyen satır, pencerede `role="alert"` taşıyan ilk öğeyi siliyordu. Tarama iletisinin kalıcı alanı da aynı niteliği taşıyordu; ilk harf yazılınca o alan siliniyordu.
**Nasıl yakalandı:** Haftalık hoyrat testi yazdı; Claude aynı tohumla yerelde üretip hata anındaki pencereyi yazdırınca silen satır bulundu.
**Düzeltme:** Yalnız bildirimin kendisi (`.notice[role=alert]`) silinir. Sürüm 5.12.2.
**Kural:** Geçici bir öğe silinirken erişilebilirlik niteliğiyle değil, yalnız ona ait bir sınıfla seçilir. Form testi alanı programla doldurup geçmez, yazıp düğmeye basar.
**Koruma:** ortak: `sablonlar/ekran-testleri/hoyrat.py` maymun bölümü (haftalık, bütün projelerde). Projede: butce-sapmasi-rapor-otomasyonu `python/tests/ekran/acilis_ve_tanitma_testi.py` (her PR'da; eski kodda kırmızı).
**Türdeş:** Bütün depolarda `[role=alert]` seçip silen kod arandı.
**Anahtar:** role=alert, remove, pencere, ileti alanı, input olayı
