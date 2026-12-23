<!-- bolum: Güvenlik ve gizlilik -->
### Elle yazılan kimlik no ve hesap maskelenmeden gidiyordu
**Etiket:** proje=sirdas · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=statik
**Nerede:** Sırdaş `src/core.js` › `findCandidates`, `AUTO_WORTH`, `insideId` (1.3.9 ve öncesi, 1.3.10'da düzeldi)
**Ne oldu:** "482 739 165 50", "tr33 0006…", "ATATÜRK CAD. NO:5" ve "SUKRU CELIK" otomatik tespit açıkken bile açık kalıyordu. Yalnız "0532 111 22 33" yazan hücre hiç taranmıyordu. Gizlenen "Adet 1005", IBAN'ın ortasını etiketleyip kalanını açık bırakıyordu.
**Kök neden:** Kalıplar tek bir düzgün yazımı arıyordu. Ölçüm seti de kuralın hedeflediği biçimlerden üretilmişti; bu yüzden %100 yakalıyor görünüyordu. Hücre ön elemesi bitişik yedi hane istiyordu.
**Nasıl yakalandı:** Portföy denetiminde insanların formda ve mesajda yazdığı 75 biçim tek tek denendi. Son iki hata düzeltmeyi büyük tabloyla denerken çıktı.
**Düzeltme:** Ayraçlı ve küçük harfli yazımlar sağlama hanesiyle tanınır; büyük harfli adres, Türkçe harfsiz ad ve tireli plaka eklendi. Numaranın içindeki sayı eşleşmesi numarayı bölmez (sirdas PR #63).
**Kural:** Bir tanıma kuralının ölçüm seti, kuralın yazdığı biçimden değil sahada yazılan biçimden kurulur. %100 sonuç setin zayıf olabileceğini düşündürür.
**Koruma:** Sırdaş `test/acik-kisisel.test.js` ve ölçüm setindeki 40 saha satırı (`test/pii-olcum.test.js`), her PR'da.
**Türdeş:** Kişisel veri tespiti yalnız Sırdaş'ta var. Öteki projelerde benzer kalıp araması yok.
**Anahtar:** maskeleme, TCKN, IBAN, telefon, ölçüm seti, recall
