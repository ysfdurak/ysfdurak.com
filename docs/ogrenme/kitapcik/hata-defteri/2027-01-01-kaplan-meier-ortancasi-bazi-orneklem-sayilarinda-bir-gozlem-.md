<!-- bolum: Ürün ve iş mantığı -->
### Kaplan-Meier ortancası bazı örneklem sayılarında bir gözlem geç
**Etiket:** proje=kesit-istatistik · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** Kesit İstatistik · docs/analysis-engine.js survival
**Ne oldu:** n=24'te 12 yerine 13; 2-200 arasında 49 sayıda yanlış.
**Kök neden:** 1-1/n çarpımları 0,5000000000000001 veriyor, eşik tam karşılaştırılıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kesit-istatistik#59: S<=.5+1e-12.
**Kural:** Çarpılarak bulunan oran eşikle tam karşılaştırılmaz; test tek örnek değil bütün n aralığını elle bulunan değerle tarar.
**Koruma:** kesit-istatistik verify-engine.cjs (n=2-400)
**Türdeş:** yok: sağkalım eğrisi hesaplayan tek proje; eşikle tam karşılaştırmanın öteki hâlleri "Doğru toplam fark çıkıyordu" kaydında sayıldı
**Anahtar:** kayan nokta, ortanca
