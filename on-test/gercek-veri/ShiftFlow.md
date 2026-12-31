# ShiftFlow: gerçek veriyle sınama
**Tarih:** 22 Aralık 2026 · **PR:** shiftflow #52

**Kaynak:** 606 gerçek Excel dosyası, 1.017 sayfa.
**Bağımsız doğru:** ayrı yazılmış Excel okuyucusu ve dosyanın kendi toplamı.
**Bulunan:** 193 sayfada bölüm ortasındaki toplamlar ve bölge satırları uyarısız kalıyordu; başlıksız listede ilk veri satırı sütun adı oluyordu. Düzeltildi.
**İngilizce ve masaüstü (22 Aralık 2026):** ABD kaynaklı 533 CSV (pandas ile karşılaştırma): farklı okunan sütun 638 → 2 (ikisi tek başına çözülemeyen tarih). Masaüstü penceresi İngilizcede 100 gerçek dosyayla sürüldü; sayı, tarih, başlık ve Excel çıktısındaki Türkçe kalıntılar düzeltildi (#55).
**Gerçek Windows, TR ve EN (23 Aralık 2026):** TR: İzmir Büyükşehir askıda fatura verisi, 22.479 satır; ilçe toplamları bağımsız hesapla aynı. EN: İngiltere perakende satışları, 84.711 satır; sonuç doğru, 12 Türkçe kalıntı düzeltildi (#59).
**Düzeltilmiş paket, gerçek Windows, EN (23 Aralık 2026):** aynı 84.711 satır; 12 kalıntı gitmiş, pivot toplamı 740.286 doğru. Üç yeni kalıntı bulundu: ekranda "Genel Toplam", dosya adında "Akşam", iletide "84.711 rows". Düzeltildi (#60); düzeltme testle ve CI'da denendi, bilgisayarda yeniden açılmadı.
**Büyük veri (23 Aralık 2026):** 254.133 satırda 20'den çok işlem ve formül; grup, özet tablo, EĞERSAY, ETOPLA bağımsız hesapla aynı. En yavaş işlem 4,2 saniye. 84.711 satır Excel'e yazılıp geri okundu, aynı. Hata yok.
**Uçtan uca İngilizce (23 Aralık 2026):** örnek akış ve verisi İngilizcede de Türkçeydi; İngilizce örnek eklendi, sayılar Türkçesiyle aynı (#61). Tarayıcı ve test ortamında denendi; Windows paketinde henüz denenmedi.
**İngilizce örnek, gerçek Windows (24 Aralık 2026, ana dal 26f6d0c):** örnek akış baştan rapora kadar götürüldü. Picking 1.500 satır, ekip özeti 11 satır, dağılım 144/417/925/14 bağımsız hesapla aynı; Excel çıktısının beş sayfası, grafiği ve posta metni İngilizce. Rapor oluşturma pencerelerinde Türkçe kalıntı bulundu, düzeltildi (#65); düzeltme testle denendi, bilgisayarda yeniden açılmadı.

**İngilizce pencereler ve hazır rapor önerisi, gerçek Windows (24 Aralık 2026, ana dal b00eb53):** rapor ayarının dört sekmesi, kaynak denetimi, arşiv sorusu, posta önizlemesi ve Excel çıktısı tamamen İngilizce; 19.667 hücre önceki koşuyla aynı, yalnız oluşturma saati farklı. Hazır rapor önerisi 9.852 satırlık uydurma satış dosyasında beş bölgenin toplamını yazdı, bağımsız hesapla kuruşuna kadar aynı. Çıkan üç görünüm kusuru #69'da düzeltildi. Posta gönderilmedi.

**3.16.0, gerçek Windows, hazır rapor önerisi (25 Aralık 2026):** UCI Online Retail Kasım 2011, 84.711 satır. Öneri 1.368 tekrarlı satırı atıp ülkeye göre tutarı topladı; Excel'e yazılan 24 ülkenin hepsi bağımsız hesapla aynı. Yeni sürüm şeridi izin istedi ve kapandı.

**Excel işlevleri (29 Aralık 2026):** 58 formül, 400 satır, LibreOffice ile karşılaştırma; ayrıca Microsoft'un yuvarlama ve hafta örnekleri. Kuruşlu tutarda yuvarlama ve Excel'den çevrilen HAFTASAY yanlıştı, düzeltildi (#76). Bilinen iki fark hata sayılmadı: MOD'da kayan nokta kalıntısı ve 0 iş günü sonrası (LibreOffice hafta sonunu pazartesiye taşıyor).

**3.17.0 paketi, gerçek Windows ve gerçek Excel (29 Aralık 2026):** uydurma 20.000 satır, 10 formül (YUVARLA, AŞAĞIYUVARLA, YUKARIYUVARLA, bölümün yuvarlanması, HAFTASAY üç tür, HAFTANINGÜNÜ üç tür). Yayımlanan paketin yazdığı 200.000 sonuç, aynı formülleri hesaplayan bilgisayardaki Excel ile aynı; telefonların baştaki sıfırı korundu. Aynı akış pencerede de hatasız çalıştı. Windows-1254 kodlu, 5.000 satırlık bozuk CSV'de alan sayısı tutmayan dört satırı da numarasıyla bildirdi.
