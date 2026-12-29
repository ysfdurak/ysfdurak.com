<!-- bolum: Ürün ve iş mantığı -->
### Üretilmiş karede geçen kural gerçek kişide arkadan boşuna uyardı
**Etiket:** proje=durus-ergonomi · tarih=2026-12-29 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** `tools/i18n/source.html` › `ONERI`, `pozOku` (taslak 2.0.26, yayına çıkmadan)
**Ne oldu:** Gövde dönmesini okuyan ağ, üretilmiş karelerde eski formülden iyi çıktığı için taslağa alınmıştı. Gerçek kişilerin karelerinde düz duran 50 kişiden 10'una "dönük" dedi; yayındaki eski kural 1'ine diyordu.
**Kök neden:** Kural yalnız üretilmiş insan modelleriyle sınandı. Sınama setinde arkadan görünen kare azdı (625 karede 30) ve sonuç yönlere bölünmeden tek yüzde olarak okundu; arkadan boşuna uyarı %29'du ama ortalamada %4 görünüyordu.
**Nasıl yakalandı:** Kullanıcının isteğiyle YouTube'da oynatılan 23 videodan 81 kare ölçüldü. Döner platformda aynı duruşta duran kişi arkaya gelince okuma 20°'ye çıktı.
**Düzeltme:** durus-ergonomi#111: gerçek kişilerle eğitilen ikinci bir ağ eklendi, iki ağın ortası alınıyor; arkadan görünende eşik daha yüksek (20°). Gerçek kişide boşuna uyarı 10/50'den 1/50'ye indi, yakalama 11/16'dan 10/16'ya.
**Kural:** Üretilmiş veriyle seçilen kural yayından önce gerçek kişide de denenir. Sonuç tek yüzdeyle değil çekim yönüne bölünerek okunur; az örnekli yön ayrıca yazılır.
**Koruma:** `durus-ergonomi/tools/e2e/arayuz-test.py` › `test_yana_egilme_ocra_giysi` (önden ve arkadan eşikler). Gerçek kişide sınama adımı `durus-ergonomi/tools/aci-sinavi/OKU.md`'de; otomatik değil, çünkü videoların kareleri depoya konamaz.
**Türdeş:** Aynı gün bakıldı: görüntüden açı okuyan başka proje yok (Video İş Etüdü deposunda vücut noktası modeli yok).
**Anahtar:** üretilmiş veri, avatar, ağ, gövde dönmesi, arkadan görünüm, boşuna uyarı, gerçek kişi, durus
