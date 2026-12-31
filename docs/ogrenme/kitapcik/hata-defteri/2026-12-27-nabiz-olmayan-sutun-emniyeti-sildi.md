<!-- bolum: Ürün ve iş mantığı -->
### Dosyada olmayan sütun kayıtlı değeri sessizce sildi: emniyet işareti, hatalı adet
**Etiket:** proje=nabiz · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Nabız: nabiz, `server/servis.js` (kontrolCsvIce), `src/cekirdek/kurallar.js` (kontrolListesiDogrula) Arıza Defteri: ariza-defteri, `server/toplu.js` (uretimYaz), `server/servis.js` (tanimCsvIce)
**Ne oldu:** Nabız: `Tip;Kod;Madde` sütunlu dosya alınınca emniyet maddeleri işaretini, kırmızı rengini ve arıza türünü kaybediyordu; hiçbir ileti çıkmıyordu. Arıza Defteri: Yalnız iş adedini düzelten dosya hatalı adedi 0'a, planlı süreyi takvim değerine çekiyordu. Pasif hücresindeki tanınmayan söz ("ayrıldı") kişiyi aktif yapıyordu.
**Kök neden:** Nabız: Olmayan sütun boş hücre, boş hücre "hayır" ve "beyaz" sayılıyordu. Arıza Defteri: Gönderilmeyen alan 0 sayılıp var olan satırın üzerine yazılıyordu.
**Nasıl yakalandı:** Yarış (27 Aralık 2026): beklenen liste elle kurulan modelden geldi; iki sürüm de yanlıştı.
**Düzeltme:** nabiz #103: söylenmeyen alan değeri korur; boş Emniyet hücresi önizlemede adıyla gösterilir ve onay ister; tanınmayan söz satır numarasıyla reddedilir. ariza-defteri #77: söylenmeyen alan kayıtlı değeri korur ve önizlemede söylenir; tanınmayan söz reddedilir.
**Kural:** Dosyada olmayan sütun var olan değeri değiştirmez; "yazmıyor", "boş" ve "hayır" üç ayrı şeydir (K5).
**Koruma:** nabiz `tests/soylenmeyen-alan.test.js` (`npm test`) · `ariza-defteri/tests/zor-veri.test.js` (`npm test`) · ortak: yok: yazma akışı projeye özgü.
**Türdeş:** Nabız'da ekran kaydı, API ve hazır listeye dönüş de düzeltildi; Arıza Defteri'nde geçmiş dosyası yalnız ekler, tanım listelerinde olmayan sütun zaten korunuyordu.
**Anahtar:** emniyet, eksik sütun, içe aktarma, kontrol listesi, CSV, üretim, hatalı adet, planlı süre, pasif
