# Gerçek veriyle sınama

Yusuf'un kararı (22 Aralık 2026): bundan sonraki testlerde gerçek hayat verisine uygunluğa da bakılır, test o tür verilerle yapılır, gerekirse veri web'den bulunur.

**Neden:** Otopano'nun rastgele testlerinde sıfır yanlış alarm vardı; internetten inen 383 gerçek iş kitabında 256 yanlış alarm çıktı ve bazı toplamlar iki kez sayılıyordu. Test verisini programı yazan akıl üretince, aklına gelmeyeni sınayamaz.

## Her turda sorulan iki soru
1. **Uygunluk:** Örnek verideki ve ekrandaki sayılar, süreler, adlar, sıra ve eksikler sahada gerçekten böyle mi? Dayanağı yayımlanmış bir veri, standart ya da Yusuf'un saha bilgisi olmalı; "makul görünüyor" yetmez.
2. **Dayanıklılık:** Program, bizim üretmediğimiz veriyle doğru sonuç veriyor mu? Sonuç, verinin kendi toplamı ya da programdan bağımsız bir hesapla karşılaştırılır.

## Bütün sürümler
Yusuf'un kararı (22 Aralık 2026): deneme yalnız Türkçe tarayıcı sürümünde yapılmaz.
- **İngilizce sürüm:** ABD dosyalarıyla (ay/gün/yıl, "1,234.50") ve İngilizce tarayıcı ayarıyla denenir; bütün ekranlar gezilir, indirilen her dosya açılır. Metin, tarih, sayı, CSV ayracı ve dosya adı ayrı ayrı bakılır.
- **Masaüstü program:** kendi penceresinde, dosyadan çıktıya kadar çalıştırılır. Tarayıcı sürümünün yeşil olması yetmez.
- Gerçek Windows ya da Excel gereken yer denenemediyse kayda "denenmedi" yazılır.

## Nasıl yapılır
1. **Bul:** Projenin tablosundaki türden veri aranır. Dosya okuyan üründe en az 50 dosya hedeflenir ve en az üç ayrı kaynaktan alınır; kendi bildiğimiz düzene benzeyenleri seçmek denemeyi boşa çıkarır.
2. **Koşulları oku:** Kaynağın kullanım koşulu ve kişisel bilgi durumu kayda yazılır. Kişisel bilgi taşıyan ya da yeniden dağıtımı açık olmayan dosya depoya konmaz, yalnız yerelde kullanılır.
3. **Çalıştır:** Bütün dosyalar tek betikle geçirilir; çökme, süre, ana sayı ve uyarılar kaydedilir. Uyarılar ham veriyle elle karşılaştırılır.
4. **Teste çevir:** Bulunan her düzen, uydurma ad ve sayılarla küçük bir örneğe dönüştürülür ve her PR'da koşar.
5. **Kaydet:** `on-test/gercek-veri/<proje>.md`: kaynaklar, dosya sayısı, bulunanlar, düzeltilenler, açık kalanlar.

Gerçek veride çıkan ortak hata türlerinin kuralları (27 Aralık 2026 zor veri turu): `docs/KONTROL_LISTESI.md` → "Kural: zor veri"; hazır zor girdiler `sablonlar/zor-veri/`.

Gerçek veri bulunamazsa kayda "bulunamadı, neden, onun yerine ne yapıldı" yazılır. Sentetik veri o zaman kullanılır ve sonuç "gerçek veriyle denenmedi" diye söylenir.

## Projeye göre ne aranır
Kaynaklar adaydır: erişim ve kullanım koşulu test başında doğrulanır.

| Proje | Aranacak gerçek veri | Bağımsız doğru |
|---|---|---|
| Otopano, ShiftFlow, Kıyas, Bütçe Sapma, Kesit Excel | Kurumların yayımladığı Excel raporları, açık veri portalları, araştırma için yayımlanmış iş kitapları | Dosyanın kendi toplamı |
| Sırdaş | Türkçe yazışma ve form örnekleri; kişisel bilgi yerine uydurma değer konmuş gerçek düzenler | Elle işaretlenmiş liste |
| Sentetik Veri Atölyesi | Aynı alanın açık veri kümeleri (dağılım ve ilişki karşılaştırması) | Yayımlanmış özet istatistik |
| Sorgu Haritası, Kesit SQL | Açık kaynak projelerdeki SQL dosyaları | Veritabanının kendi sonucu |
| Ölçü Eleği, Kesit Power BI | Herkese açık Power BI örnek dosyaları | Power BI'daki kullanım |
| Termin Olasılığı, Pusula | Yayımlanmış proje takvimleri, açık kaynak projelerin iş kayıtları | Gerçekleşen bitiş tarihi |
| Nabız, Nabız Analiz, Arıza Defteri | Açık bakım ve arıza veri kümeleri | Yayımlanmış ölçüler, elle hesap |
| Duruş | Yayımlanmış ergonomi vaka örnekleri, gerçek iş videoları | Uzman puanı |
| Video Zaman Etüdü | Gerçek iş videoları | Elle kronometre |
| Kalkan | Resmî iş kazası istatistikleri, yayımlanmış risk değerlendirmeleri | Belgedeki puan |
| Destek Merkezi, İvme, Zimmet, Emanet | Açık çağrı ve talep kayıtları; süre ve dağılımlar | Yayımlanmış ölçüler, Yusuf'un saha bilgisi |
| Teşvik Laboratuvarı | Yayımlanmış prim ve teşvik örnekleri | Belgedeki hesap |
| Warehouse Decision Lab | Yayımlanmış depo süreleri, üretici ekipman değerleri | Literatürdeki aralık |
| Aday Atölyesi, Diyalog Atölyesi | Yayımlanmış iş ilanları ve görüşme soruları | Alan uzmanı görüşü |
| Kesit İstatistik, Kesit Python | Ders konusuna uyan açık veri kümeleri | Bağımsız kütüphane hesabı |
| Kıvılcım, İngilizce Atölyesi | Zorluk ve sıklık için yayımlanmış listeler (ör. kelime sıklığı) | Kaynaktaki sıra |
