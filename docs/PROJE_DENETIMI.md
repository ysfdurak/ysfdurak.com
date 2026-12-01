# Proje denetimi: bulgu bakışları ve kayıt biçimi

Aralık 2026'daki 38 maddelik GitHub denetim kaydından (GH-001…GH-038) çıkan kalıcı bakış listesi. `proje-denetimi`
becerisi bu belgeyi okur; yeni proje yayından önce ve var olan proje büyük sürümde bu gözle taranır.

## 1. Bakışlar (her biri: neye bakılır → hangi test kanıt sayılır)

| # | Bakış | Neye bakılır | Kanıt sayılan test |
|---|---|---|---|
| 1 | Kimlik doğrulama | Belirteç imzası gerçekten doğrulanıyor mu (JWKS/RS256, anahtar dönüşü, `exp/nbf/iss/aud`)? Ortak parola var mı? | İmzasız, süresi geçmiş, yanlış `aud` belirteç reddedilir (Pusula GH-001, Nabız GH-011) |
| 2 | Yetki olumsuz testleri | Her rolün yapamaması gereken iş 403 mü dönüyor (400/500 değil)? | Rol × işlem matrisi testi (Pusula GH-002) |
| 3 | Vekâlet ve iz | Başkası adına işlem kim tarafından yapıldı görünüyor mu? | İz tablosu + test (Nabız) |
| 4 | Entegrasyon güvenilirliği | Yeniden deneme çift kayıt açıyor mu? | Aynı `Idempotency-Key` ile ikinci istek aynı yanıtı döner (Arıza Defteri GH-016) |
| 5 | Veri kaynağı etiketi | Ekrandaki sayı canlı mı örnek mi? | Her yanıtta `veriKaynagi` alanı + test (Nabız Analiz, Emanet) |
| 6 | Sızıntı | Maskeleme/anonimlik yan kanallardan (öznitelik, belge değişkeni, ödül, devir kaydı) delinir mi? | Saldırgan korpus testi (Sırdaş GH-017, İvme GH-009) |
| 7 | Bağımsız referans | Hesaplar başka bir kaynakla (tablo, Excel, SciPy) karşılaştırılıyor mu? | Referans değer testi (Video Zaman Etüdü, Kesit İstatistik) |
| 8 | Kalibrasyon ve duyarlılık | Tahmin/varsayım ne kadar oynak, kullanıcı görüyor mu? | Sapma göstergesi, duyarlılık tablosu testi (Termin, Teşvik) |
| 9 | Model ve istem sürümü | Yapay zekâ değerlendirmesi hangi model/istemle yapıldı, rapora yazılıyor mu? | Sürüm özeti + değişince değerlendirme seti kapısı (Diyalog) |
| 10 | Sınır durumlar | Baştaki sıfır, Türkçe büyük/küçük harf, boş hücre, desteklenmeyen sözdizimi | Sınır durum testi; desteklenmeyende uyarı (Kıyas, Sorgu Haritası) |
| 11 | Performans bütçesi | Büyük dosyada süre kabul edilebilir mi? | CI'da ölçülen bütçe (ShiftFlow Excel yazma) |
| 12 | Erişilebilirlik | Karşıtlık, etiket, odak, iç içe etkileşim, taşma | axe taraması masaüstü + telefon (Kıvılcım GH-028) |
| 13 | Tek kaynak | Birden çok depoya kopyalanan içerik kaynağından sapmış mı? | Üreteç → kopya bayt karşılaştırması (Kesit vaka GH-036) |
| 14 | İddia = kanıt | Sitedeki "çalışıyor/doğrulandı" cümlesi bir teste/belgeye bağlı mı? | Durum kartı + eskime denetimi (ysfdurak.com GH-037) |
| 15 | Durum belgesi | `DURUM.md` sürümle eşleşiyor mu, eski "henüz kurulmadı" kalmış mı? | `tools/durum-kontrol.mjs` (GH-038) |
| 16 | İnsan kabulü | Windows'ta elle, alan uzmanı, öğretmen gibi yalnız kullanıcının yapabileceği testler | Kabul listesi `DURUM.md › Sonraki adım` ve hafızadaki yapılacaklar |

## 2. Kayıt biçimi (Excel ya da Markdown, aynı sütunlar)

`Kayıt ID · Proje · Depo · Bakış · Öncelik (P0–P3) · İlgili dosya · Bulgu · Risk · Önerilen işlem · Kabul testi ·
Kanıt ve güven düzeyi · Durum · Onay · Sorumlu · Hedef tarih · Notlar`

- **Kanıt ve güven düzeyi:** `Kodda doğrulandı` (dosya:satır okundu, test çalıştı) · `Belgede görüldü` · `Öneri` (görülmedi, olası).
- **Durum:** `Düzeltildi` (commit/PR yaz) · `Zaten karşılanıyor` (nerede olduğunu yaz) · `Karşı görüş` (neden) · `Kullanıcıda` (link + komut).
- Karşı görüş geçerli bir sonuçtur: bulgu belgedeki beklentiye uymuyorsa ya da maliyeti faydasından büyükse gerekçeyle kapatılır.

## 3. Sıra
1. Depoyu klonla, testleri çalıştır (kırmızıysa önce onu yaz).
2. Bakışları uygula; her bulgu için önce **başarısız olan testi** yaz, sonra düzelt.
3. Kanıtı olmayan iddiayı (README, site kartı, `DURUM.md`) ya kanıtla ya geri çek.
4. Kayıt dosyasını güncelle, PR aç; kullanıcının yapacaklarını bağlantı ve komutla ver.
