<!-- bolum: Ürün ve iş mantığı -->
### Vardiya saatleri kodda sabitti
**Etiket:** proje=ariza-defteri,nabiz,nabiz-analiz,zimmet,emanet · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Vardiya hesabı yapan beş uygulama (24 Aralık 2026)
**Ne oldu:** 07-15-23 ya da 12 saatlik düzende çalışan depoda kayıt yanlış vardiyaya yazılıyor, yanıt süresi mesai dışını da sayıyordu.
**Kök neden:** Bir deponun düzeni kural sanıldı.
**Nasıl yakalandı:** "Bu programı başka bir depo kursa" sorusu.
**Düzeltme:** Saat, çalışma günü ve tatil ayarlanır; Nabız ailesinde tek kaynak Arıza Defteri.
**Kural:** Saat, gün, tatil, birim adı gibi kurumdan kuruma değişen değer ayardır; tek yerde durur ve başka düzenle test edilir.
**Koruma:** `zimmet` tests/buyume.test.js, `emanet` tests/test_toplu_cihaz_vardiya.py, `ariza-defteri` ve `nabiz` tests/kuruma-hazir.test.js, `nabiz-analiz` tests/test_kuruma_hazir.py.
**Türdeş:** Destek'te vardiya yalnız etikettir, saat hesabına girmez. İvme, Duruş ve Zaman Etüdü'ne bakılmadı.
**Anahtar:** vardiya, 12 saat, tatil, sabit değer
