<!-- bolum: Ürün ve iş mantığı -->
### Geriye bükülen bilek REBA ve RULA'da nötr sayıldı
**Etiket:** proje=durus-ergonomi · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** durus-ergonomi, `tools/i18n/source.html` (derlenen `index.html`, `en/index.html`): `calcREBA`, `calcRULA`, çalışma kâğıdının bilek satırı; `tools/e2e/referans.mjs`
**Ne oldu:** Elle yazılan ya da açı çizimine dokunarak girilen eksi bilek açısı (ör. −27°) REBA'da 2, RULA'da 3 yerine 1 puan aldı; aynı ekranda çizim "2" ya da "3" yazıyordu. 300.000 duruşluk örneklemde son puan REBA'da 24.085, RULA'da 11.626 satırda düşük çıktı.
**Kök neden:** Bilek açısı otomatik ölçümde hep artı geldiği için eşikler yalnız artı yönde yazılmıştı (`a.wr<=15`); sonradan eklenen çizim eksi bölge sundu ama hesap güncellenmedi. Bağımsız referans (`referans.mjs`) aynı eksiği taşıyordu ve rastgele deneme bileği yalnız 0…40 arasında üretiyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): bilek +40 ile −40 karşılaştırması; mutlak değerli bağımsız referansla 300.000 duruş; denetçi çizim bölgesinin yazdığı açıyı (−27, −10) hesaba vererek doğruladı.
**Düzeltme:** durus-ergonomi #98: bilek iki yönde aynı puanlanır (mutlak değer); çalışma kâğıdı satırı ve bağımsız referans da. Gövde, boyun, üst kol geriye hareketi yönteme göre ayrı puanlıyor, doğruydu.
**Kural:** İşaretli (artı/eksi) bir girdi alan her eşik iki yönde de tanımlanır ve test edilir; arayüzün sunduğu her seçenek (çizim bölgesi, liste) hesabın verdiği sonuçla otomatik karşılaştırılır. Bağımsız referans, sınanan aralığın dışında kalan girdide bağımsız değildir.
**Koruma:** durus-ergonomi tools/e2e/puan-karsilastir.mjs (CI: `kontroller.yml`, "REBA/RULA bağımsız tablolarla aynı mı"): her eklem −60…150° yöntemin tanımıyla, 12.672 eksi açı birleşimi referansla, 45 çizim bölgesinin etiketi hesapla; ortak: yok: yönteme özgü puan kuralı, metin taramasıyla yakalanmaz.
**Türdeş:** REBA, RULA ve OWAS'ta gövde, boyun, üst kol, ön kol, diz tek tek tanımla sınandı: yalnız bilek yanlıştı. RULA gövde ekstansiyonu yöntemde tanımsız (uygulama 2 verir), eksi diz açısı +0 sayılır: PR'da karar sorusu.
**Anahtar:** bilek, ekstansiyon, eksi açı, mutlak değer, REBA, RULA, açı çizimi, aciBolge, çalışma kâğıdı, referans
