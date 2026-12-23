# Bütçe Sapma: gerçek veriyle sınama
**Tarih:** 22 Aralık 2026 · **PR:** butce-sapmasi-rapor-otomasyonu #62

**Kaynak:** programın kabul ettiği düzene çevrilmiş dış veri; TÜİK tüketici fiyat endeksi (2025=100).
**Bağımsız doğru:** bağımsız hesap.
**Bulunan:** hesap doğru. Demodaki giderler 2020–2026 arasında yılda yaklaşık %10 artıyordu; 2020–2025 gerçek enflasyona göre yeniden ölçeklendi (Yusuf'un onayıyla). 2026 aynı kaldı (3.449,38 M TL), 2025 toplamı 3.004,13 → 2.505,94 M TL.
**İngilizce ve masaüstü:** İngilizce örnek ve şablonlar aynı veriyle yenilendi; 211 Python testi ve Power Query şablonunun 236.726 formülü aynı sonucu verdi.
**Gerçek Excel, TR ve EN (23 Aralık 2026):** Power Query şablonunun 81.951 sayısı iki dilde aynı, toplamlar beklenenle eşit. Makronun İngilizce raporu Türkçesiyle aynı sayıları verdi; 183 saniyeden 50 saniyeye indi. Grafik eksenleri, eksik İngilizce şablon ve Türkçe kalıntılar düzeltildi (#67). Veri programın kendi örnek seti; gerçek bir şirketin bütçesi değil.
**Yenilenen özet (23 Aralık 2026):** "üst üste aleyhte ay" gerçek Excel'de hep 0 çıkıyordu, düzeltildi (#68). Gerçek Excel'in hesapladığı 114.080 hücre LibreOffice ile, makro özetinin 229 hücresi Python ile aynı.
**Büyük veri (23 Aralık 2026):** Gerçek ölçekte uydurma iki bütçe (en büyüğü 80 bölüm, 120 kalem, 672.000 tutar): toplamlar bağımsız hesapla aynı. Rapor yavaştı, hızlandı (#70). En büyük boyutta rapor yaklaşık 8 dakika sürüyor ve 4,8 GB bellek istiyor.
