<!-- bolum: Ürün ve iş mantığı -->
### HTML içerikli .xls ve parolalı dosyada yalnız "okunamadı" yazıyordu
**Etiket:** proje=ShiftFlow · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ShiftFlow, `shiftflow/engine/io.py` (24 Aralık 2026)
**Ne oldu:** WMS'in indirdiği `.xls` adlı web sayfası, parolalı `.xlsx` ve yarım inmiş dosya aynı iletiyi alıyordu. Kullanıcı ne yapacağını bilemiyordu.
**Kök neden:** Türe yalnız uzantıdan bakılıyordu, motorun hatası tek cümleye çevriliyordu.
**Nasıl yakalandı:** Portföy denetiminde her türden dosya denendi.
**Düzeltme:** İlk baytlara bakılıyor. Web sayfası okunuyor (en dolu tablo, birleşik hücre bildirilir); parola, bozuk/yarım, Excel olmayan, eski XML ve kilitli dosyanın iletisi ayrı.
**Kural:** Dosya türü uzantıdan değil ilk baytlardan belirlenir. Hata iletisi tek neden ve tek adım söyler.
**Koruma:** `tests/test_dosya_turu.py` (eski kodda 11 kırmızı).
**Türdeş:** kiyas KIY-04 aynı konu (başka PR). Tarayıcı demosunun dosya penceresi `.xls` seçtirmiyor; sürüklenen dosyada çalışıyor.
**Anahtar:** xls, HTML, parola, EncryptedPackage, sihirli bayt, WMS dışa aktarma
