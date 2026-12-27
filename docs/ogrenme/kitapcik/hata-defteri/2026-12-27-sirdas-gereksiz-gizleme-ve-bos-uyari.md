<!-- bolum: Ürün ve iş mantığı -->
### Sızıntı düzeltmesi açık kişinin soyadını da gizledi, sıradan nota boş uyarı verdi
**Etiket:** proje=sirdas · tarih=2026-12-27 · ciddiyet=dusuk · bulan=claude · uygulanir=statik
**Nerede:** sirdas, `src/core.js` (exactName, holdsToken)
**Ne oldu:** "Elif Su Koç" gizliyken "ali Koç, Elif Su geldi" cümlesinde Ali'nin soyadı da gizlendi. "[Müşteri adı 2 kez geçti]" notu açılamayan etiket diye bildirildi.
**Kök neden:** Komşu sözcük denetimi yalnız büyük harfle başlayan ada bakıyordu. Etiket bildirimi, başlık ile sayının yan yana gelmesini yeterli sayıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): denetçi rastlantı cümleleri ve sıradan notlar yazdı.
**Düzeltme:** sirdas #71: önünde bilinen bir ilk ad olan soyadı gizlenmez, bildirilir; alt çizgisiz yazıda sayım (kez, satır, gün) etiket sayılmaz.
**Kural:** Sızıntıyı kapatan kuralın bedeli de ölçülür; yalnız güvenle ayırt edilen durum gevşetilir, belirsiz olan gizli kalır.
**Koruma:** sirdas `test/virgullu-tablo.test.js` (CI: `npm test`). ortak: yok: ad ve etiket kuralları Sırdaş'a özgü.
**Türdeş:** "Koç, Su içti" ve "Sayın Koç, Elif Su" iki türlü okunduğu için değiştirilmedi.
**Anahtar:** sırdaş, aşırı gizleme, boş uyarı, rastlantı sözcüğü, sayım notu
