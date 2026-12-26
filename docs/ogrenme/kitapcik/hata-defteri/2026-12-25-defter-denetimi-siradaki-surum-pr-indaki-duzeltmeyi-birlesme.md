<!-- bolum: Claude'un çalışma ortamı -->
### Defter denetimi Sıradaki sürüm PR'ındaki düzeltmeyi birleşmemiş sayıp ortak PR'ları kırmızıya düşürdü
**Etiket:** proje=ortak · tarih=2026-12-25 · ciddiyet=orta · bulan=ci-test · uygulanir=hepsi
**Nerede:** `tools/hata_defteri_canli.py` (`atif_durumu`, `onden_doldur`); `site-kontrolu.yml` defter-depolar işi
**Ne oldu:** Ortak şablon PR'ı #693 defter-depolar'da kırmızı kaldı: "Rolün göremediği sayfada ... düzeltme ana dalda değil (emanet#102 açık)". emanet#102, sürüm düzeni gereği bilerek taslak duran "Sıradaki sürüm" PR'ı.
**Kök neden:** Sürüm düzeni (24 Aralık 2026) acil olmayan düzeltmeleri projenin taslak "Sıradaki sürüm" PR'ında biriktiriyor; canlı defter denetimi ise açık her PR'ı "düzeltme ana dalda değil" sayıyordu. İki kural birbirini bilmiyordu: kaydı yazan her PR, sürüm yayınlanana dek kırmızıda kalıyordu.
**Nasıl yakalandı:** #693'ün defter-depolar işi yeniden koşturulunca aynı satırla yine kırmızı çıktı.
**Düzeltme:** Açık, taslak ve başlığı "Sıradaki sürüm" ile başlayan PR yeni bir durum alır (`sirada`) ve kırmızı sayılmaz. PR birleşmeden kapanırsa `kapandi` yine kırmızıdır; taslak olmayan ya da başka başlıklı açık PR eskisi gibi kırmızı. GraphQL sorgusu `isDraft` ve `title` da alır (tek sorgu kalır).
**Kural:** Yeni bir iş düzeni (sürüm, taslak, kapı) eklenince onu denetleyen araçlara da öğretilir: düzenin bilerek beklettiği şey denetimde aykırılık sayılmamalı, düzen dışı kalan yine sayılmalı.
**Koruma:** `tools/test_hata_defteri_canli.py` (`test_siradaki_surum_taslagi`, `test_birlesmemis_duzeltme_kirmizi`'de `sirada`); site kontrolünün birim testlerinde koşar. Ortak: denetim tek yerde (bu depo), bütün projelerin kayıtlarını kapsar.
**Türdeş:** pr.sh `taban_kapisi` ve yük kapısı açık PR durumuna bakmıyor; başka "açık PR = kırmızı" kuralı bulunmadı.
**Anahtar:** hata defteri, defter-depolar, sıradaki sürüm, taslak PR, sürüm düzeni, yanlış kırmızı
