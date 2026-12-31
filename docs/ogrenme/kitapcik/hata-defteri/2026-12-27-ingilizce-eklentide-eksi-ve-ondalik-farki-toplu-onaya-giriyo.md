<!-- bolum: Ürün ve iş mantığı -->
### İngilizce eklentide eksi ve ondalık farkı toplu onaya giriyordu
**Etiket:** proje=otopano · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, `excel/src/Otoformul.vba` (GroupOf)
**Ne oldu:** Toplu onaya girmemesi gereken türler, açıklama metninde Türkçe sözcük aranarak ayrılıyordu. Arayüz İngilizceyken açıklama İngilizce yazıldığı için hiçbiri bulunmuyor, eksi, ondalık ve birden fazla adaylı değerler tek "Evet" ile düzeltilebiliyordu. Yayımlanmadan bulundu.
**Kök neden:** Karar, kullanıcıya gösterilen (çevrilen) metinden okunuyordu; sınama yalnız Türkçe arayüzde koşuyordu.
**Nasıl yakalandı:** Üçüncü güçlendirme (27 Aralık 2026): yeni açıklama eklenirken derlenen dosyada metnin sözlükle sarıldığı görüldü.
**Düzeltme:** otopano #35: karşılaştırılan metin de aynı sözlükten geçiyor.
**Kural:** Program kararı ekrandaki metinden okunmaz; okunuyorsa sınama her arayüz dilinde koşar.
**Koruma:** otopano `excel/test/ar/eslesme.py` ("İngilizce arayüzde toplu onay satırları Türkçedekiyle aynı"; CI, eklenti işi) ortak: yok: kural bu ürünün eşleşme ve okuma koduna özgü.
**Türdeş:** Eklentide `.Detail` üzerinden karar veren başka yer yok; web'de açıklama iç değerde hep Türkçe, çeviri ekranda yapılıyor. Öteki depolarda aranmadı.
**Anahtar:** çeviri, LX, toplu onay, InStr, İngilizce
