<!-- bolum: Sunucu, yük ve yayın -->
### Tarayıcı testi günün senaryosuna bağlıydı, kod değişmeden kırmızıya döndü
**Etiket:** proje=diyalog-atolyesi · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Diyalog Atölyesi `tests/tarayici/duman_test.py` (23 Aralık 2026)
**Ne oldu:** Yalnız bir paket güncellemesi birleşince ana dal kırmızı oldu. PR'da aynı test bir gün önce yeşildi.
**Kök neden:** Test ilk "Başla" düğmesine basıyordu; o düğme günün senaryosunu açar ve her gün değişir. 23 Aralık'ta ekip yönetimi senaryosu gelince raporda doğru olarak yaklaşım notu çıktı, test ise çıkmamasını bekliyordu.
**Nasıl yakalandı:** Birleştirme sonrası ana dal denetimi; günün senaryosu tarih tarih hesaplanınca neden görüldü.
**Düzeltme:** Test, adıyla seçilen sabit bir senaryo açar (diyalog-atolyesi #79). Uygulama kodu değişmedi.
**Kural:** Test, güne göre değişen içeriği (günün senaryosu, günün sorusu, "bugün") açmaz; sabit bir kayıt seçer ya da tarihi kendisi verir.
**Koruma:** `diyalog-atolyesi/tests/tarayici/duman_test.py`, her PR'da; artık günden bağımsız.
**Türdeş:** Günün içeriği olan öteki projelerin testlerinde (Kıvılcım, İngilizce Atölyesi) aranmadı.
**Anahtar:** günün senaryosu, tarihe bağlı test, kırılgan test, duman testi, ana dal kırmızı
