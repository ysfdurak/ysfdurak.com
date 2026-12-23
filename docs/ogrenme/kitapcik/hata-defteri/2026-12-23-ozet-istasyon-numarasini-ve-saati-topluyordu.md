<!-- bolum: Ürün ve iş mantığı -->
### Özet istasyon numarasını, günün saatini ve müşteri numarasını topluyordu
**Etiket:** proje=otopano · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Otopano `html/src/data.js`, `html/src/ozet.js`, `excel/src/Otopano.vba`, `excel/src/Otooz.vba` (23 Aralık 2026)
**Ne oldu:** Kesit'in 34 veri dosyasından bazılarında ana sayı anlamsızdı: from_station toplamı 58,5 bin, Saat toplamı 3.129, referred_by toplamı 1.988. Banka müşteri listesi "stok" sayıldı, doğum tarihi "180 günden eski" diye raporlandı.
**Kök neden:** Sayı olan her sütun ölçü sayılıyordu; kimlik yalnız "no, kod, id" gibi sözcüklerden tanınıyordu. Testler toplamın doğruluğuna bakıyordu, toplanan şeyin anlamına bakmıyordu.
**Nasıl yakalandı:** Farklı konulardan 34 dosyada özetin seçtiği ana ölçü tek tek okundu.
**Düzeltme:** İstasyon ve `..._by` numaraları kimlik, 0-24 arası Saat dönem, birim fiyat ortalama; doğum tarihi olay tarihi değil. İki tarihten satırların sıralı olduğu seçilir (otopano #23).
**Kural:** Kendi karar veren üründe test yalnız hesabı değil seçimi de denetler: hangi sütun, hangi tarih, toplam mı ortalama mı.
**Koruma:** `html/test/gercek.js` ve `excel/test/ar/runduz.py`, her PR'da: `yolculuk.xlsx`, `musteri.xlsx`.
**Türdeş:** Aynı kural tarayıcı sürümünde ve eklentide düzeltildi. Portföyde ana ölçüyü kendisi seçen başka ürün taranmadı.
**Anahtar:** ana ölçü, istasyon, saat, referred_by, birim fiyat, doğum tarihi, SplitCamel, Otopano
