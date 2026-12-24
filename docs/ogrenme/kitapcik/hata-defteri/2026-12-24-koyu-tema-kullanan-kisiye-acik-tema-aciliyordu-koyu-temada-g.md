<!-- bolum: Arayüz -->
### Koyu tema kullanan kişiye açık tema açılıyordu; koyu temada görev paneli okunmuyordu
**Etiket:** proje=kesit-istatistik · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-istatistik, `docs/app.js` (tema satırı), `docs/v10.css` (24 Aralık 2026)
**Ne oldu:** Seçim yapılmamışsa her zaman açık tema geliyordu. Koyu seçen kişide ise 120 dersin görev panelinde beyaz zemin üstünde beyaza yakın yazı vardı (karşıtlık 1,2).
**Kök neden:** Varsayılan sabit "light" yazılmıştı. Panelin zemini tema değişkeni yerine `#fff` idi.
**Nasıl yakalandı:** Koyu tercihli tarayıcıyla açıldı; varsayılan değişince 18 ekranın karşıtlığı ölçüldü, ikinci hata böyle çıktı.
**Düzeltme:** `docs/tema.js` `<head>`'de çalışır; Otomatik / Açık / Koyu. Panel, "İçeriğe geç", tehlikeli düğme ve "orta" etiketi koyu temada okunur.
**Kural:** Varsayılan tema değişirse bütün ekranların koyu hâli ölçülür. Zemin rengi elle yazılmaz, tema değişkeninden alınır.
**Koruma:** kesit-istatistik `tests/tarayici_on_test.py`
**Türdeş:** kesit-excel sistem tercihini uyguluyor (kod okundu). Denetim kanıtına göre öteki üçü de koyu açılıyor.
**Anahtar:** koyu tema, prefers-color-scheme, karşıtlık, varsayılan
