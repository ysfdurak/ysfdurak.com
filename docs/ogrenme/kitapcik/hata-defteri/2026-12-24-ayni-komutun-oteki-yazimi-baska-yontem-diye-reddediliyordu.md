<!-- bolum: Ürün ve iş mantığı -->
### Aynı komutun öteki yazımı "başka yöntem" diye reddediliyordu
**Etiket:** proje=kesit-sql · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-sql · `dialect.js` › `yontemSartlari`; `c41.js` (dba-yetki/4 elle yazılmış şart) (24 Aralık 2026)
**Ne oldu:** `RIGHT OUTER JOIN` yazan doğru cevap `RIGHT JOIN` isteyen görevde "yöntem eksik" aldı.
**Kök neden:** Metindeki yöntem adı olduğu gibi düzenli ifadeye çevriliyordu; SQL'de isteğe bağlı sözcük (OUTER) düşünülmedi.
**Nasıl yakalandı:** Eş yazım taraması: çözümdeki JOIN'i OUTER'lı ve OUTER'sız yazıp denetime vermek.
**Düzeltme:** `yontemRe`: LEFT/RIGHT/FULL JOIN adında OUTER isteğe bağlı. Elle yazılmış bir şart da düzeltildi.
**Kural:** Yöntem adını metinden türeten kural, o adın bütün geçerli yazımlarını kabul etmeli; test eş yazımları da göndermeli.
**Koruma:** `tests/yontem-sarti.cjs` 4. bölüm (progress-quality.yml), `tests/tarayici_on_test.py`
**Türdeş:** Bütün elle yazılmış `must` kuralları ve `arena-data.js` JOIN kuralları tarandı: bir tane bulundu (dba-yetki/4), düzeltildi.
**Anahtar:** OUTER JOIN, eş yazım, yöntem şartı, haksız ret
