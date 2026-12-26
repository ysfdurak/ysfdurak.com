# Otopano: gerçek veriyle sınama
**Tarih:** 22 Aralık 2026 · **PR:** otopano #8

| Kaynak | Dosya | Depoya kondu mu |
|---|---|---|
| Enron iş kitapları | 383 | Hayır, kişisel bilgi var |
| data.gov | 170 | Hayır |
| Nijerya hazine ödemeleri, Defra tarım sayımları, veri temizleme örnekleri | 62 | Hayır |
| Seçme raporlar (TBB, TOBB, ABD Hazinesi, IIE, QBE) | 6 | Hayır |

**Bağımsız doğru:** dosyanın kendi genel toplamı; kalan uyarılar ham satırlarla elle karşılaştırıldı.
**Bulunan:** üst satırın iki kez sayılması, yan nottaki "total", bölüm toplamı, ölçüt satırı, yıl başlığı, dipnot, saçma stok eşiği, değeri olmayan son ay. Hepsi düzeltildi; düzenler `otopano/html/test/gercek/` altında.
**Açık kalan:** satırları farklı türden olan tabloda genel toplam anlamsız.
**İngilizce ve masaüstü (22 Aralık 2026):** 120 gerçek dosya İngilizce açıldı, 35 çıktı karşılaştırıldı. ABD aylık listesi, İngilizce CSV ve Excel, elle dönüştürme araçlarının ay/gün ve binlik okuması düzeltildi (#10). Eklenti LibreOffice'te denendi.
**Gerçek Excel, TR ve EN (23 Aralık 2026):** aynı İzmir ve İngiltere verileri. Tek kırılımlı özet hata veriyordu, düzeltildi (#16); sonra bütün sayılar bağımsız hesapla aynı.
**Yenilenen özet (23 Aralık 2026):** tarayıcı çıktısı gerçek Excel'de tümüyle `#NAME?` veriyordu, düzeltildi (#17). Tarayıcı çıktısı ve eklenti TR ve EN açıldı; İngiltere verisinde Aralık 2011 433.668, yıl 8.998.791, bağımsız hesapla aynı.
**Büyük veri (23 Aralık 2026):** 254.133 satırlık İngiltere satışı (tutar toplamı 4.385.268,75) 11,5 saniyede açılıyor, toplam aynı. Medyan, eğilim çizgisi, yoğunluk eğrisi ve iki dönüştürme çöküyordu; numara sütunları toplanıyordu, düzeltildi (#21).
**Büyük veri, gerçek Excel (23 Aralık 2026):** eklenti 84.711 satırla (Kasım 2011). İlk denemede satışı durum listesi sanıp −20,5 yazdı, düzeltildi (#22). Sonra 30 Kasım 59.150,98, önceki gün 72.219,20, dönem toplamı 1.461.756,25 ve adet 26.482, bağımsız hesapla aynı. Özet 30–45 saniyede kuruldu.
**Özetin seçimi (23 Aralık 2026):** Kesit'in 34 veri dosyası (sentetik, en büyüğü 116.517 satır); ana ölçü, tarih ve toplama biçimi tek tek okundu. İstasyon numarası, günün saati ve müşteri numarası toplanıyordu, müşteri listesi stok sanılıyordu (#23); 6 günlük hafta 7 günle kıyaslanıyordu (#24). Düzeltmeden sonra gerçek Excel'de 19 Ağustos haftası 312,6 bin ve %1,9 düşük, bağımsız hesapla aynı.

**Gerçek Excel, hata hücresi ve başlıksız liste (24 Aralık 2026, ana dal 8b0885b, uydurma örnek dosyalar):** `hata_hucresi.xlsx`: "hata veren hücreler boş bırakılacak" sorusu çıktı, toplam 18.177 ve özette "Toplam eksik … (satır 6, 11)". `basliksiz.xlsx`: 59 kayıt, 51.149. İkisi de beklenenle aynı. Küçük eksik: kartın altı "20 satırın Tutar toplamı" diyor, değeri olan 18 satır.

**Yönetici özeti 1.1.2 ve 1.1.3, gerçek Excel (24 Aralık 2026):** 84.711 satırlık Kasım 2011 verisinde 30 Kasım 59.151 ve adet 26.482, önceki sonuçla aynı. Kuruşlu 9.852 satırlık uydurma satış verisinde Kasım 2026 cirosu 2.937.421 ve adet 2.698 bağımsız hesapla aynı; 1.1.2'de adet başına ciro kartı çıkmadı, 1.1.3'te 1.088,74 (bağımsız hesapla aynı). Modül geçici dosyada denendi, kurulu eklenti değiştirilmedi.

**Tarayıcı–eklenti eşitliği (24 Aralık 2026, uydurma örnek dosyalar):** girintili adlar 26.101, öğretim yılı 5.185, gösterge tablosu 93.862 ve saat biçimli süreler iki sürümde de beklenenle aynı (otopano#30, LibreOffice). **Açık kalan:** gerçek Excel.

**Gerçek Excel, DÜŞEYARA ve ÇAPRAZARA (25 Aralık 2026, 1.2.0, uydurma veri):** 40.000 sipariş, 3.000 ürün. İki komut da tarihi tarih biçiminde getirdi; 40.000 satırın hepsi bağımsız hesapla aynı, listede olmayan 86 kod doğru bildirildi.

**Gerçek Excel, 1.3.0 dalı, çok tablolu gerçek dosyalar (26 Aralık 2026, 1.3.0 taslağı birleşmedi):** Berka banka verisi (8 ilişkili tablo tek kitapta, `trans` 400.000 satır) ve Enron derlemesinden tohumla seçilen çok sayfalı iş kitapları. Banka: sormadan bakiye toplandı (manşet 14.501,2 Mn; doğru ölçü tutar, bağımsız toplam 2.382.296.425,7), tarih kod sayıldı, hesap numarasının ortalaması kart oldu; okuma yaklaşık 4 dakika. Kadro listesi: 597 kayıt dendi, kişi satırı 538. Çok sayfalı iki raporda düz tablo kurulurken çöktü. Başlıksız listede durdu. Kendi ürettiğimiz dokuz tek tablolu dosyada sayılar beklenenle aynıydı. **Açık kalan:** beş iş kitabı ve banka verisinin öteki yedi sayfası denenmedi; bulgular düzeltilmedi.

**Toplam denetimi ve eşleşme kontrolü, gerçek dosyalar bozularak (26 Aralık 2026, 1.3.0 taslağı; tarayıcı Chrome'da, eklenti LibreOffice düzeneğinde):** 8 gerçek rapor sayfasında bağımsız bulunan toplamlar tek tek bozuldu: 110 bozulmanın 28'i yakalandı, bozulmamış sayfalarda yanlış alarm yok, iki sürüm 194 dosyanın hepsinde aynı sonucu verdi. Sayım satırları ("Count") hiç denetlenmiyor. Eşleşme kontrolü 1.486 anahtarda: boşluk, Türkçe harf, yazım hatası, noktalama ve sayı-metin farklarının 554'ünün 554'ü doğru bulundu; kısaltma 0/25, baştaki sıfır 0/40, farklı kaynakların ülke adları 9/142. "Güvenli" işaretlenen 494 önerinin hepsi doğru. İki sürüm yalnız Türkçe I/İ büyük harfinde ayrıştı (53 anahtar; gerçek Excel'de doğrulanmadı). **Açık kalan:** deneme betikleri depoda değil; gerçek Excel koşusu yapılmadı.

**26 Aralık 2026, eşleşme kontrolü: tarih, baştaki sıfır, ek ve kısaltma (taslak dal, yayımlanmadı).** Kaynaklar: S&P 500 şirketlerinin Wikipedia'daki adı ile SEC'deki adı (CIK ile eşlendi, 484 farklı yazım), Haziran 2019 yabancı sermayeli firmalar listesinden 96 gerçek Türk unvanı (karşı yazımı biz ürettik: kısaltmalı, açık ve kısa ad). Tarayıcı işlev düzeyinde, eklenti LibreOffice'te; gerçek Excel'de denenmedi. S&P'de doğru öneri 39'dan 376'ya çıktı, yanlış öneri 0; Türk unvanlarında 55/55, 39/39 ve 93/95; listede olmayan 48 Türk firması ve 250 S&P şirketiyle kurulan tuzakta yeni kurallardan yanlış öneri çıkmadı (eski yazım hatası kuralından 4, hiçbiri kendiliğinden uygulanmıyor). Kullanıcının sahadan anlattığı durumlar (13 haneli barkod sonda boşlukla, baştaki sıfır, 1.1.2026 ile 01.01.2026) 310 anahtarda tam. İki sürüm 484 S&P adının 10'unda ayrışıyor: `VISA INC.` ile `Visa Inc.` için tarayıcı "Türkçe karakter farkı" diyor, eklenti eşleşmiş sayıyor. Tarayıcı gerçek yükleme akışında tarih ve barkod farkını okurken kendisi giderdiği için bu ikisi yalnız eklentide öneri olarak çıkıyor. Ayrıntı: Otopano deposu `docs/ESLESME_SOZLUGU.md`.
