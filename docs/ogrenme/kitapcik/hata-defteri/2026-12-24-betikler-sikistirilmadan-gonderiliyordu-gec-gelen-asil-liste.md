<!-- bolum: Sunucu, yük ve yayın -->
### Betikler sıkıştırılmadan gönderiliyordu; geç gelen asıl liste ekranın altında kaldığı için görünmüyordu
**Etiket:** proje=emanet · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** emanet · `emanet/api.py` (24 Aralık 2026)
**Ne oldu:** Üst bölüm kısalınca telefon açılış ölçümü (LCP) 3,3-4,2 saniye çıktı. Liste önceden de bu saatte geliyordu, yalnız ilk ekranda değildi.
**Kök neden:** `app.js` 283 KB düz gidiyordu; sıkıştırma ters vekile bırakılmıştı, kurumun vekilinde açık olması garanti değil.
**Nasıl yakalandı:** EM-06 PR'ında CI ekran testi (kayma bölümü) kırmızı oldu.
**Düzeltme:** Herkese açık düz dosyalar gzip ile gider (84 KB). Ölçüm sınırı gevşetilmedi.
**Kural:** Açılış ölçümü bozulunca önce asıl içeriğin ne zaman geldiğine bakılır; sınır gevşetmek ya da yazıyı büyütüp ölçümü kandırmak düzeltme değildir.
**Koruma:** emanet `tests/test_kalan_24.py`, `tests/ekran/ekran.json` (kayma); yedi depoda `tests/statik.test.*`
**Türdeş:** ariza-defteri, nabiz, kalkan, zimmet, diyalog-atolyesi, termin-olasiligi ve destek-merkezi de düz gönderiyordu; hepsinde kapatıldı (`server/statik.*`). pusula-is-takip ve ivme-oneri-kaizen ölçüldü, zaten sıkıştırıyor.
**Anahtar:** LCP, gzip, açılış, app.js, ters vekil
