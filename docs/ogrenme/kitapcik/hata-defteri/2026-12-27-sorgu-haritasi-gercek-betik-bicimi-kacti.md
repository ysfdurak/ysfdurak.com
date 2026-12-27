<!-- bolum: Ürün ve iş mantığı -->
### Tek ifadelik testler geçerken gerçek betik biçimleri iki yarışta da kaçtı
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-27 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi, `web/js/lexer.js`, `web/js/parser.js`, `web/js/jinja.js`
**Ne oldu:** Oracle `/` düzeldikten sonra eşi Databricks defter satırında çıktı. Kendi taramamızın ilk koşusunda 148 dosyada yalnız yeni sürüm bildirim veriyordu; Oracle `&_IF` satırlarında gerçek tablo kaybı ve PostgreSQL'de `UPDATE @sema.tablo` yazımında çökme de taramada, ara düzeltmelerde görüldü.
**Kök neden:** Her düzeltme yalnız raporda geçen yazımla sınanıyordu; bütün dosyada iki sürüm arasındaki fark taranmıyordu.
**Nasıl yakalandı:** 44 açık kaynak deposundan 7.422 dosyada yayındaki sürümle fark taraması (27 Aralık 2026).
**Düzeltme:** sorgu-haritasi #77: farkların tamamı sınıflandı, haklı olmayanlar kök nedene göre kapatıldı.
**Kural:** Ayrıştırıcı değişince gerçek dosyalarda iki soru taranır: "eski susuyordu, yeni bildiriyor mu" ve "eskide olan tablo yenide yok mu". Her fark ya düzeltilir ya da haklı olduğu yazılır.
**Koruma:** sorgu-haritasi `tests/yaris-kalanlari.test.mjs` (CI'da `cd mcp && npm test`). Tarama CI'da koşmaz: depolar dışarıdan klonlanıyor. ortak: yok: kural bu okuyucuya özgü.
**Türdeş:** sqlfluff ve TPC girdileri (2.587) ile iki hakem kümesinin dosyaları da aynı biçimde tarandı.
**Anahtar:** fark taraması, defter, COMMAND, SQL*Plus, dbt, açık kaynak derlem
