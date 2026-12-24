<!-- bolum: Sunucu, yük ve yayın -->
### Power BI eğitimi açılırken 161 dersin bütün metni birden iniyordu
**Etiket:** proje=kesit-powerbi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-powerbi, kaynak dalı `app/build/ghpack.sh`; `app/app.js` (`render`) (24 Aralık 2026)
**Ne oldu:** Açılış paketi 4,67 MB (sıkıştırılmış 1,43 MB) idi; tek harf değişince hepsi yeniden iniyordu.
**Kök neden:** Paket boyutunun bir üst sınırı vardı ama sınır bugünkü boyuta göre yükseltiliyordu; içinde ilk ekranda kullanılmayan ne olduğu sorulmamıştı. Sıkıştırılmış paketin yarısına yakını ders metniydi.
**Nasıl yakalandı:** Beş uygulamanın ilk 3,5 saniyede indirdiği boyut yan yana ölçüldü.
**Düzeltme:** Ders metinleri 30 dosyaya ayrıldı, ders açılınca iniyor. Açılış paketi 2,58 MB (0,79 MB). 4 kat yavaş işlemcide hazır olma, yüklü makinede art arda iki ölçüm: 5,3 ve 4,1 sn → 4,5 ve 3,8 sn.
**Kural:** Boyut sınırı aşılınca sınır yükseltilmez, ilk ekranda kullanılmayan bölüm ayrılır. Bölünen paket kaynakla alan alan karşılaştırılır. İnmeyen parçanın iletisi ve "Yeniden dene" düğmesi olur.
**Koruma:** kesit-powerbi kaynak `app/build/govde-denetim.cjs`, `app/build/budget.cjs`; main `tests/govde.cjs`; ikisinde `tests/tarayici_on_test.py`
**Türdeş:** kesit-python zaten böyle çalışıyor (kod okundu). kesit-sql denetimde aynı sınıfta sayıldı, bakılmadı.
**Anahtar:** açılış, paket boyutu, sonradan yükleme, bütçe
