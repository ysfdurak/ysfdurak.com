<!-- bolum: Ürün ve iş mantığı -->
### Kitap yenilenince çözülmüş sorular başka soruya kayıyordu
**Etiket:** proje=unite-atolyesi · tarih=2027-01-01 · ciddiyet=orta · bulan=on-kontrol · uygulanir=unite-atolyesi,ysfdurak.com,kesit-istatistik
**Nerede:** `tools/ogrenme-kitap.py` → Ünite Atölyesi'nin Projeler kitabı
**Ne oldu:** Yayındaki kitapla yenisi karşılaştırılınca aynı kimlik 2.007 soruda başka soruya düşüyordu. Kitap yenilenseydi "çözüldü" ve "yanlış yaptın" bilgisi hiç görülmemiş sorulara geçecekti. Yayına çıkmadan bulundu.
**Kök neden:** Soru kimliği sıra numarasıydı; araya yeni kayıt ya da konu girince sonrakiler kayıyordu. İlerleme ise kimlikle saklanıyor.
**Nasıl yakalandı:** Yayından önce canlı kitap indirildi, aynı kimlikteki soru metinleri yenisiyle karşılaştırıldı.
**Düzeltme:** Kimlik defteri (`docs/ogrenme/kitap/kimlik.json`): aynı ünitedeki aynı soru hep aynı kimliği taşır, yeni soru eski kimliği alamaz. Canlıdaki 3.171 sorunun 3.166'sı kimliğini korudu, 5'i kitaptan çıkmıştı.
**Kural:** Kullanıcı kaydı bir kimliğe bağlıysa o kimlik sıra numarası olmaz. İçerik yenilenmeden önce canlıdakiyle aynı kimliğin aynı şeyi gösterdiği denetlenir.
**Koruma:** `tools/kitap_kimlik.py` CI'da: kitap deftere uymuyorsa ya da araya soru girince kimlik kayıyorsa durur.
**Türdeş:** unite-atolyesi: beş ders kitabının canlı dosyaları depodakiyle birebir aynı, kimlikler sabit · ysfdurak.com: düzeltildi · kesit-istatistik: cevap "ders kimliği + sıra" ile tutuluyor, derse ortadan soru eklenirse kayar; bugün eklenen soru yok, yeni soru dersin sonuna yazılır
**Anahtar:** kimlik, ilerleme, sıra numarası, içerik yenileme, Ünite Atölyesi
