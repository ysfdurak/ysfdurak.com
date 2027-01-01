<!-- bolum: Ürün ve iş mantığı -->
### CV kontrolü büyük harfli beceriyi bulmuyor, "R"yi her metinde buluyordu
**Etiket:** proje=aday_atolyesi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** `web/app.js` › cvReport
**Ne oldu:** "MICROSOFT EXCEL" bulunamadı, "R" ve "C" her CV'de geçiyor göründü.
**Kök neden:** toLocaleLowerCase(tr) I harfini ı yapıyor; arama sözcük sınırına bakmıyordu. Depodaki ortak katlama kullanılmamıştı.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** aday_atolyesi#114: ortak `katla` ile aranır; bir iki harfli beceri ayrı sözcük olarak, uzunlar metnin her yerinde. Çekim eki listesiyle yapılan ilk düzeltme "müşterilerimizle" ve "Python3"ü kaçırdığı için geri alındı.
**Kural:** Arama daraltılırken eskiden bulunan gerçek yazımlar (ekli, bitişik, rakamlı) da denenir; testte tek harfli, büyük harfli ve ekli örnek bulunur.
**Koruma:** `aday_atolyesi/tests/checks.cjs` (CI)
**Türdeş:** yok: serbest metinde kısa beceri adı arayan ekran yalnız Aday'da; öteki projelerin arama kutusu kullanıcının yazdığını parça olarak arar ve ortak `katla` işlevini kullanır
**Anahtar:** I/ı, includes, sözcük sınırı, CV
