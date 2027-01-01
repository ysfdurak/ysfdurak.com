<!-- bolum: Ürün ve iş mantığı -->
### Özet tabloda tıklanan sayının "eşdeğer" formülü başka sonuç verdi
**Etiket:** proje=kesit-excel · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** Kesit Excel · docs/motor/pivot.js esdegerFormul
**Ne oldu:** 7.165 hücrenin 598'inde formül ile sayı farklıydı.
**Kök neden:** Say değer sütununun boşlarını da sayıyordu; boş öğe "null", ondalık öğe noktalı yazılıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kesit-excel#56: "<>" ölçütü, "" ölçütü, virgüllü yazım, joker kaçışı.
**Kural:** Uygulamanın ürettiği formül, ürettiği ekrandaki sayıyla bütün örnek veride geri hesaplanır.
**Koruma:** `kesit-excel/tests/ileri-hoyrat.test.mjs`
**Türdeş:** yok: ekrandaki sayıya eşdeğer formül yazan tek proje Kesit Excel
**Anahtar:** özet tablo, eşdeğer formül
