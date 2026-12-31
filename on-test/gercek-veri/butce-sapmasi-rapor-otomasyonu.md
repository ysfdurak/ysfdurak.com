# Bütçe Sapma: gerçek veriyle sınama
**Tarih:** 22 Aralık 2026 · **PR:** butce-sapmasi-rapor-otomasyonu #62

**Kaynak:** programın kabul ettiği düzene çevrilmiş dış veri; TÜİK tüketici fiyat endeksi (2025=100).
**Bağımsız doğru:** bağımsız hesap.
**Bulunan:** hesap doğru. Demodaki giderler 2020–2026 arasında yılda yaklaşık %10 artıyordu; 2020–2025 gerçek enflasyona göre yeniden ölçeklendi (Yusuf'un onayıyla). 2026 aynı kaldı (3.449,38 M TL), 2025 toplamı 3.004,13 → 2.505,94 M TL.
**İngilizce ve masaüstü:** İngilizce örnek ve şablonlar aynı veriyle yenilendi; 211 Python testi ve Power Query şablonunun 236.726 formülü aynı sonucu verdi.
**Gerçek Excel, TR ve EN (23 Aralık 2026):** Power Query şablonunun 81.951 sayısı iki dilde aynı, toplamlar beklenenle eşit. Makronun İngilizce raporu Türkçesiyle aynı sayıları verdi; 183 saniyeden 50 saniyeye indi. Grafik eksenleri, eksik İngilizce şablon ve Türkçe kalıntılar düzeltildi (#67). Veri programın kendi örnek seti; gerçek bir şirketin bütçesi değil.
**Yenilenen özet (23 Aralık 2026):** "üst üste aleyhte ay" gerçek Excel'de hep 0 çıkıyordu, düzeltildi (#68). Gerçek Excel'in hesapladığı 114.080 hücre LibreOffice ile, makro özetinin 229 hücresi Python ile aynı.
**Büyük veri (23 Aralık 2026):** Gerçek ölçekte uydurma iki bütçe (en büyüğü 80 bölüm, 120 kalem, 672.000 tutar): toplamlar bağımsız hesapla aynı. Rapor yavaştı, hızlandı (#70). En büyük boyutta rapor yaklaşık 8 dakika sürüyor ve 4,8 GB bellek istiyor.
**Uçtan uca, TR ve EN, gerçek Excel (23 Aralık 2026):** makro 5.11 boş şablondan kuruldu; dil düğmesi, panelin bütün sayfaları, kaynak önizleme, hesap testi (192 kontrol) ve rapor iki dilde denendi. İki dildeki genel raporun 22.824 sayısı aynı, yalnız okunan dosyaların boyutu farklı. İngilizce Power Query şablonunun sayfaları gezildi; "Original budget" ve "Storage" seçimleri sonucu değiştirdi. Bulunan kalıntılar (ör. Explanations sayfasında "Yazan" ve "Tarih") düzeltildi (#69).

**Makro 5.11.3, gerçek Excel (24 Aralık 2026, uydurma örnek veri):** Ekim'in 9 tutarı metin yapıldı (`1,234`, `12,345 TL`, `(1,500)`, `1.234,50`, `0,125` …). Uyarı 6 belirsiz tutarı hücre adresiyle yazdı, belirsiz olmayan 3'ünü saymadı. Direktörlük ve Mal Kabul özetindeki tutarlar Python motoruyla kuruşuna kadar aynı (gerçekleşen 3.434.080.578,17).

**Yönetici özeti, makro 5.11.4 ve Power Query, gerçek Excel (24 Aralık 2026, uydurma örnek veri):** On aylık ve yalnız Ekim raporu üretildi. Sütunlar sıfırdan başlıyor, makroda tek ayın iki sütunu ortada. İki sürümde Ekim aynı: gerçekleşen 358.066.542,14, bütçe 393.352.301,76. Power Query özetinde eşik metni yarım kalıyordu; düzeltilmiş şablonda tam okundu (#77). Küçük fark: Power Query'de tek ayın sütunları sola yaslı.

**Makro 5.11.6, gerçek Excel (25 Aralık 2026):** 15 modül elle eklendi, panel kuruldu. "Yeni sürüm var mı?" 5.11.6 yazdı ve 5.12.0 sayfasını açtı; sayfadaki makro sürümü de 5.11.6. **Açık kalan:** `Kurulum.vbs` denenmedi.

**`Kurulum.vbs`, gerçek Windows (29 Aralık 2026, v5.12.1):** Excel VBA proje erişimi kapalıyken betik durdu, nedenini ve elle kurulum yolunu yazdı, yarım dosya bırakmadı.
Erişim kullanıcının onayıyla geçici açılınca betik dosyayı sıfırdan kurdu, sonra var olan dosyayı yedekleyip güncelledi; çalışma geçmişi korundu. İki durumda sentetik test 198/198. Üretilen direktörlük raporunda beklenen 68 tutarın 68'i var, hata hücresi yok. Çıkan kusur: geçmişte başlangıç zamanı 46385,49 görünüyor (projenin "Sıradaki sürüm" taslağında düzeltildi). Erişim yeniden kapatıldı.
