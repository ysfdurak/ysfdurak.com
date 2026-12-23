# Sırdaş: gerçek veriyle sınama
**Tarih:** 22 Aralık 2026 · **PR:** sirdas #52

**Kaynak:** gerçek Excel dosyalarının bütün sütunları (kişisel bilgi içerdiği için depoya konmadı).
**Bağımsız doğru:** maskeli dosyanın ham metni ve geri açılmış hâli.
**Bulunan:** **sızıntı:** tarih biçimli hücreye yazılmış metin maskeli dosyada açık kalıyordu, sızıntı denetimi de görmüyordu; çok küçük sayılar 0 oluyordu; aynı görünen iki sayı karışıyordu; birleşik başlıklı dosya geri açılmıyordu. Düzeltildi.
**Açık kalan:** büyük/küçük harf farkı olan aynı değer tek etiket alır (tasarım).
**İngilizce ve masaüstü (22 Aralık 2026):** 30 gerçek dosya İngilizcede temiz. Açılışta örnek ile kullanıcının dosyasının karışması düzeltildi (#56).
**Gerçek Excel (23 Aralık 2026):** İzmir askıda fatura verisi, 22.479 satır, İngilizce bölme. Maskeli kitapta anahtar bulunamıyordu, düzeltildi (#58). Sonra bütün satırlar geri açıldı, etiket kalmadı. Tutar toplamı 6.575.317,63 yerine 6.575.317,69 çıktı: 34 sayı iki asıl değere birden uyuyor ve bölme bunları "belirsiz" diye bildiriyor. Türkçe bölme Türkçe Office ister, bu bilgisayarda denenemedi.
**Büyük veri (23 Aralık 2026, sirdas #60):** İngiltere satışları, 84.711 satır × 9 sütunun hepsi: ilk denemede altı tür sapma (toplam kayması, metin → sayı, saat, yazılış). Düzeltmeden sonra 742.679 hücrede ve beş özet tabloda fark 0. İzmir askıda fatura, 22.479 satır: fark 0. Tarayıcıda 1,5 milyon hücre maskelendi; sınır 2 milyon.
