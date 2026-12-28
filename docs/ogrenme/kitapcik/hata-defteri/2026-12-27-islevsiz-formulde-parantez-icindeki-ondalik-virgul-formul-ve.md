<!-- bolum: Ürün ve iş mantığı -->
### İşlevsiz formülde parantez içindeki ondalık virgül #FORMÜL verdi
**Etiket:** proje=kesit-excel · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kesit-excel, `docs/motor/formul.js` (`yazimBul`)
**Ne oldu:** B1 = 100 iken `=B1*(1+0,2)` 120 yerine #FORMÜL verdi; `=B1*(1-0,05)`, `=B1/(1+0,25)`, `=(1+0,2)*B1` de aynı. KDV ve zam hesabının en yaygın Türkçe yazımı çalışmıyordu. `=YUVARLA(B1*(1+0,2);2)` ve `=B1*(1+20%)` çalışıyordu.
**Kök neden:** Yazım (Türkçe mi İngilizce mi) tahmini üç ipucuna bakıyordu: `;` var mı, Türkçe işlev adı var mı, parantez DIŞINDA virgül var mı. Üçü de yoksa İngilizce sayılıyor ve `(1+0,2)` iki bağımsız değişken gibi okunuyordu. Parantezin işlev parantezi mi gruplama parantezi mi olduğu ayırt edilmiyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026), denetçi ajanın kendi kitabıyla; aynı ifade nokta yazımıyla LibreOffice 24.2'de 120 veriyor.
**Düzeltme:** kesit-excel #49: virgülü saran en içteki parantez gruplama paranteziyse (önünde işlev adı ya da `)` yoksa) formül Türkçe yazımdır. İşlev ve LAMBDA çağrısı parantezinde eski kural sürer (`=TRUNC(-7,9)` İngilizce).
**Kural:** Girdinin yazımını (dil, ayraç, biçim) tahmin eden kod, tahminin ipuçlarını tek tek testte gösterir: her ipucu için "var" ve "yok" satırı, bir de iki okumaya da uyan girdi; tahmin tutmazsa hata iletisi neyin nasıl okunduğunu söyler (K3 ile aynı aile: yazım sessizce tahmin edilmez).
**Koruma:** kesit-excel `tests/zor-veri-27-aralik.test.mjs` (`npm test`, CI `test` işi): 10 Türkçe formül ve İngilizce yazımın bozulmadığını gösteren 9 doğrulama. ortak: yok: yazım tahmini bu deponun formül motoruna özgü.
**Türdeş:** `yazimBul` çağıran beş yer (`belirtec`, `cevir`, `izgara.js`, `makro-ui.js`, `mcp/server.mjs`) aynı işlevi kullandığı için birlikte düzeldi. Adı iki dilde aynı olan işlevde tek virgül (`=ABS(-7,9)`) hâlâ İngilizce okunuyor: karar gereken olarak PR'da.
**Anahtar:** ondalık virgül, yazimBul, #FORMÜL, parantez, Türkçe yazım, KDV, LAMBDA
