<!-- bolum: Ürün ve iş mantığı -->
### "X kullan" ve "geçici tablo oluştur" diyen görevde yöntem aranmıyordu
**Etiket:** proje=kesit-sql · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-sql · `dialect.js` › `YONTEM_DESEN` (24 Aralık 2026)
**Ne oldu:** Geçici tablo dersi, geçici tablo yazmadan bitirilebiliyordu.
**Kök neden:** Desen yalnız "X ile" ve "X kullanarak" kalıplarını tanıyordu; aynı isteğin emir kipi ("kullan") ve `#tablo` adı kapsanmadı.
**Nasıl yakalandı:** Metinde "kullan" geçen bütün görevleri listeleyip şartı olmayanlara bakarak.
**Düzeltme:** Desene "kullan" kipi ve `#ad` için CREATE TABLE / INTO şartı eklendi. "kullanıcı", "kullanabilirsin" şart doğurmaz.
**Kural:** Metinden kural türeten desen yazılırken önce metindeki bütün söyleyişler listelenir; desenin yakalamadığı kalıplar da gözden geçirilir.
**Koruma:** `tests/yontem-sarti.cjs` 5. bölüm, `tests/tarayici_on_test.py`
**Türdeş:** Aynı taramada proje-tsql/2, ts-proc-ileri/3 ve pratik sh04 da çıktı, kapsandı. Parantez içi bağımsız değişkenli adlar (`NTILE(4) ile`, `NULLIF(...) kullan`) hâlâ kapsam dışı: 23 görev, karar için rapora yazıldı.
**Anahtar:** yöntem şartı, kullan, geçici tablo, desen
