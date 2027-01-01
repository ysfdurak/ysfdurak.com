<!-- bolum: Ürün ve iş mantığı -->
### Kitap yenilenince çözülmüş sorular başka soruya kayıyordu
**Etiket:** proje=unite-atolyesi · tarih=2027-01-01 · ciddiyet=orta · bulan=on-kontrol · uygulanir=statik
**Nerede:** `tools/ogrenme-kitap.py` → Ünite Atölyesi'nin Projeler kitabı
**Ne oldu:** Yayındaki kitapla yenisi karşılaştırılınca aynı kimlik 2.007 soruda başka soruya düşüyordu. Kitap yenilenseydi "çözüldü" ve "yanlış yaptın" bilgisi hiç görülmemiş sorulara geçecekti. Yayına çıkmadan bulundu.
**Kök neden:** Soru kimliği sıra numarasıydı; araya yeni kayıt ya da konu girince sonrakiler kayıyordu. İlerleme ise kimlikle saklanıyor.
**Nasıl yakalandı:** Yayından önce canlı kitap indirildi, aynı kimlikteki soru metinleri yenisiyle karşılaştırıldı.
**Düzeltme:** Kimlik defteri (`docs/ogrenme/kitap/kimlik.json`): aynı ünitedeki aynı soru hep aynı kimliği taşır, yeni soru eski kimliği alamaz. Canlıdaki 3.171 sorunun 3.166'sı kimliğini korudu, 5'i kitaptan çıkmıştı.
**Kural:** Kullanıcı kaydı bir kimliğe bağlıysa o kimlik sıra numarası olmaz. İçerik yenilenmeden önce canlıdakiyle aynı kimliğin aynı şeyi gösterdiği denetlenir.
**Koruma:** `tools/kitap_kimlik.py` CI'da: kitap deftere uymuyorsa ya da araya soru girince kimlik kayıyorsa durur.
**Türdeş:** unite-atolyesi: beş ders kitabının canlı dosyaları depodakiyle birebir aynı, kimlikler sabit · ysfdurak.com: düzeltildi · kesit-istatistik, kesit-sql, kesit-python, kesit-excel, kesit-powerbi: alıştırma kaydı "ders + sıra" ile tutuluyor; son soru turlarında soru eklenmedi, sıra değişmedi, kayma yok. Yeni alıştırma dersin sonuna eklenir · ingilizce-ogrenme-atolyesi: kayıt kelime ve ders kimliğiyle, sıra yok · kivilcim-zihin-oyunlari: sorular oyun sırasında üretiliyor, soru kaydı yok · ysfdurak.github.io, kiyas, sorgu-haritasi, sentetik-veri-atolyesi, tesvik-laboratuvari, measure-sieve, sirdas, durus-ergonomi, video-zaman-etudu, butce-sapmasi-rapor-otomasyonu, ShiftFlow, warehouse-decision-lab, otopano: soru ve soru ilerlemesi yok
**Anahtar:** kimlik, ilerleme, sıra numarası, içerik yenileme, Ünite Atölyesi
