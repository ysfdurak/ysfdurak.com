<!-- bolum: Ürün ve iş mantığı -->
### Özet cümlesi eksi toplamın eksisini yazmadı
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2027-01-01 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=statik,masaustu
**Nerede:** Bütçe · python/analiz.py _tl
**Ne oldu:** −779,9 mn TL, 779,9 mn TL göründü.
**Kök neden:** Biçimleyici mutlak değer alıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** butce-sapmasi-rapor-otomasyonu#86: toplam işaretli yazılır.
**Kural:** Mutlak değer yalnız yön cümlede sözle yazılıyorsa alınır.
**Koruma:** `butce-sapmasi-rapor-otomasyonu/python/tests/test_analiz.py`
**Türdeş:** yok: toplamı hazır cümleye mutlak değerle yazan biçimleyici yalnız Bütçe Sapma'nın özetinde (Python, makro ve Power Query birlikte düzeltildi)
**Anahtar:** eksi toplam, abs, özet cümlesi
