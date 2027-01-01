<!-- bolum: Ürün ve iş mantığı -->
### Geri alınan iş öncül bağını sessizce kaybetti
**Etiket:** proje=termin-olasiligi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** Termin Olasılığı · src/cekirdek/duzenle.ts
**Ne oldu:** Termin yanlış hesaplandı.
**Kök neden:** Öncülün kodu öteki sekmede değişmişti, bulunamayan bağ atlandı.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** termin-olasiligi#79: kurulamayan bağ adıyla yazılır.
**Kural:** Geri alma eksik kaldıysa neyin eksik olduğunu söyler.
**Koruma:** `termin-olasiligi/tests/yedek-ve-geri-al.test.ts`, `termin-olasiligi/tests/e2e/uc_durum.py`
**Türdeş:** yok: işler arasında öncül bağı kurup geri alma sunan tek proje Termin
**Anahtar:** geri al, iki sekme, öncül
