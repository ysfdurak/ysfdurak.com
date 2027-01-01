<!-- bolum: Ürün ve iş mantığı -->
### Excel'de arada boş satır varken hata yanlış satır numarasıyla söylendi
**Etiket:** proje=kalkan · tarih=2027-01-01 · ciddiyet=dusuk · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** kalkan · server/ice-aktar.js xlsxOku
**Ne oldu:** 7. satırdaki hata "3. satır" diye yazıldı.
**Kök neden:** Boş satırlar .xlsx içinde hiç yazılmaz; okuyucu satırları art arda diziyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kalkan#94: satır numarası <row r> özniteliğinden alınır; aradakiler dizide delik kalır.
**Kural:** Dosya satırı numarası dosyanın kendi numarasından alınır, okuma sırasından değil.
**Koruma:** `kalkan/tests/on-test-18-kararlar.test.js`, bozma xlsx-satir-no. ortak: yok: .xlsx okuyucu yalnız bu projede
**Türdeş:** yok: sunuculu projelerde kendi .xlsx okuyucusu olan iki proje var; Termin'inki hata iletisinde satır numarası söylemez (kod okundu)
**Anahtar:** xlsx, satır numarası, boş satır
