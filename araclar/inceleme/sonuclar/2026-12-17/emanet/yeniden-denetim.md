# Emanet: yeniden denetim (16 Aralık 2026, http://localhost:8100/, Chromium 1366x900, her deneme temiz oturum)

Sonuç: 17 iddianın 15'i düzelmiş, 1'i kısmen (M5), 1'i kalmış (M34). Yeni bulgu: 7.

**Kapsam sınırı:** Denetimin sonunda sunucu bu adrese günlük demo alanı sınırını uyguladı (HTTP 429, "Bugün bu adresten çok sayıda demo alanı açıldı"). Sınırı aşmaya çalışılmadı. Bu yüzden denenemeyenler en altta.

| M | Durum | Kanıt |
| --- | --- | --- |
| M1 | Düzelmiş | TR "İlk tepki, ortanca (127 çağrıda ölçüldü)" 11 dk; EN "measured on 127 calls" 11 min; kişi sütunu iki dilde dolu ve aynı |
| M2 | Düzelmiş | Ayrılık sonrası 2 çözüm (Murat 1, Derya 1): "Konuyu düzenli çözen kimse yok"; %100 iddiası yok. Dökümde 2 kişi 1'er çözümde de aynı. Aynı kökün kalıntısı: N1 |
| M3 | Düzelmiş | Elif ayrıldıktan sonra 7/30/90 gün: kapanan 53/218/494 = kişi toplamı 53/218/494; satır "Elif Kaya, Ayrıldı". Otomasyonda fark: N5 |
| M4 | Düzelmiş | Senaryolardan sonra 17 açık = süzgeçte 15+1+1, tesisi boş satır yok. Başka oturumda Ölçüler: 15 açık = 13+1+1 |
| M5 | Kısmen | İddiadaki 23 Eyl, 7 Eki, 21 Eki noktaları artık sabit (28 / 30,2 / 28,5). Ama 18 Kas ve 2 Ara hâlâ değişiyor: N4 |
| M14 | Düzelmiş | Kemal'in ilk oturumu 29 Aralık (EN CSV'de de). Yeni kaydedilen Elif 21-30 Aralık izni de plandan düşüyor |
| M15 | Düzelmiş | Elif 21-30 Aralık izinliyken ortak oturumlar 31 Aralık'ta başlıyor; "O günlere oturum konmadı" yazıyor. Devralanın izni de (Derya 16-22 Aralık) sayılıyor |
| M16 | Düzelmiş | Elif plan haftalarının hiçbirinde yok; "6 Ocak 2027 günü ayrılıyor: plana öğretmen ya da öğrenen olarak girmez" |
| M18 | Düzelmiş | Devir kapandıktan sonra kart maddesi duruyor, sayaç 1/5; indirilen tutanakta da var |
| M19 | Düzelmiş | Cevap; kutu, "+", "İzledi", devralan değişimi sonrası duruyor; kaydedince yenilemede de var. EN aynı |
| M29 | Düzelmiş | 0, -5, 1.5, 99999: "1 ile 10.000 arasında bir tam sayı yaz", çağrı kapanmıyor (EN aynı). Boş bırakınca aynı hata: N2 |
| M34 | Kalmış | 21:52'de #907, WMS: gündüzcü Elif Kaya'ya gidiyor. Gerekçe "Bu vardiyada ekipten kimse yok…" diyor, hemen ardından yine "Vardiyadakiler arasında modelin en uygun bulduğu kişi" diyor. EN'de de aynı çelişki |
| M47 | Düzelmiş | 2030 kaydı atlanıyor: "tarih gelecekte (1)", aralık 2 Aralık'ta bitiyor (TR/EN). Not: yarının tarihi (17.12.2026) hâlâ kabul ediliyor |
| M48 | Düzelmiş | Tek cihaz (EL-013) kalınca model tablosu 1 cihaz / 1 çağrı; hurdaya ayrılanların çağrıları sayılmıyor |
| M49 | Düzelmiş | "41 aktif cihaz hurdaya ayrılacak… yeniden bas"; ilk basışta veri değişmiyor; liste değişince yeniden soruyor (EN uyarısı da var) |
| M52 | Düzelmiş | EN takvim CSV'si ve devir tutanağı baştan sona İngilizce |
| M71 | Düzelmiş | Son gün 25 Aralık, Murat 21 gün yok: Elif hiçbir "geride" listesinde yok; 5 günde (ayrılıktan önce) doğru olarak var |

## Yeni bulgular

### N1 · Blocker · Kişi ayrılınca geçmiş çağrıları konu toplamından siliniyor; talep ve pay yanlış çıkıyor (M2 ile aynı kök)
- Adımlar: Elif Kaya, son gün 25 Aralık, Devri başlat; hemen "Devri tamamla" (iki basış). Riskler, sonra Biri yoksa > Murat Özkan, 21 gün.
- Görülen: /api/risk Sipariş dalgası 33 çözüm, günde 0,37 iken 1 çözüm, günde 0,01 oldu. Stok uyuşmazlığı 36→25, WMS adres 34→25, Rapor 34→27, Barkod 31→28. Murat için bu konuda "%100'ünü çözüyor" ve 21 günde 0,2 çağrı yazıyor; oysa 90 günün 33 çağrısından 1'ini çözmüştü ve eski tempo 21 günde yaklaşık 7,7 çağrı eder.
- Etki: Ayrılıktan sonra ek bekleme ve çağrı beklentisi olduğundan çok düşük görünüyor.

### N2 · Major · Süre boş bırakılınca açılıştan beri geçen süre uyarısız yazılıyor (M29'un yakın yolu)
- Adımlar: #910, not yaz, süre önerisini (151) sil, boş bırak, Kapat.
- Görülen: "Çözen: Murat Özkan · 1293 dk". Alanın yanında boşun ne anlama geldiği yazmıyor.

### N3 · Major · Aktarma gerekçesi, o an vardiyada olan kişiyi yerinde değil sayıyor
- Adımlar: 21:53'te #912 > Doğru ekip Donanım > Aktar (iki ayrı oturumda aynı).
- Görülen: "Gebze… şu an yerinde bakabilecek kimse yok (Selin Koç akşam, …)" ve çağrı Tuzla'daki Onur Yıldız'a gidiyor. Selin akşam vardiyasında (16-24) ve Ölçüler > Tesisler'de Gebze'nin yerinde bakanı. Selin yoğun olduğu için atlanmış olabilir; öyleyse yazan neden yanlış.

### N4 · Major · Plan kaydedip 30 gün simüle edince grafiğin son iki geçmiş noktası değişiyor (M5 kalıntısı)
- Adımlar: Eğitim > Bu planı kaydet > 30 gün sonrasını simüle et > Riskler, "Tablo olarak".
- Görülen: 18 Kas 30,1→29,5; 2 Ara 28,7→25,3 (yüksek 4→3). Son nokta 16 Aralık tarihiyle 25,2→18,9. Kayıt ile simülasyonun payı ayrılmadı; simülasyon sonrası ekranda bunu açıklayan bir not olup olmadığına bakılamadı.

### N5 · Major · Otomasyon senaryolarından sonra "kapanan" ile kişi toplamı tutmuyor (M3'ün başka yolu)
- Adımlar: Otomatik çözümler'de Kurulum onaysız, Yazıcı, Rapor gelmedi senaryolarını çalıştır, "Evet, çözüldü"; Ölçüler 30 gün.
- Görülen: kapanan 216, kişi toplamı 213 (başlangıçta 213 = 213). Başka oturumda 214'e 213. Ölçüler'de farkı açıklayan bir satır ya da not yok. Nedeninin insansız kapanan çağrılar olduğu çıkarımdır.

### N6 · Major · İngilizce envanter içe aktarma aynı modeli ikiye bölüyor
- Adımlar: ?lang=en#cihaz, kutunun kendi örneğindeki "printer" türüyle: no;tür;model;tesis / YZ-13;printer;Zebra ZT410;Gebze.
- Görülen: İki "Zebra ZT410 printer" satırı: 1 cihaz / 0 çağrı ve 6 cihaz / 18 çağrı. Cihaz başı çağrı yanlış (3 ve 0; doğrusu 18/7 = 2,6).

### N7 · Major · 60 günden uzun izin kontrol edilmeden kaydediliyor, ekranda başka kişinin sonucu kalıyor
- Adımlar: Tarihli izin > Murat Özkan, 21.12.2026 - 31.03.2027 > Kontrol et > İzni kaydet.
- Görülen: Kontrol "En fazla 60 günlük izin kontrol edilir" diye reddediyor, ama alttaki sonuç önceki kişinin (Murat'ı yedek gösteriyor) ve "İzni kaydet" açık kalıyor; izin 21 Ara - 31 Mar olarak kaydediliyor.

Küçük not (gerileme): EN çağrı geçmişinde Türkçe metin var: "Bu vardiyada ekipten kimse yok (izinde, raporlu…)", "İşlemde: yeniden opened", "Kapalı: açan kişi çözüldüğünü onayladı".

## Uçtan uca gerileme denemesi
- Sorunsuz: çağrı kapat, açan "çözülmedi" deyince yeniden açılma, ikinci kapanış ve onay; aktarma ve ikinci aktarımda müdür kararı; izin kaydet; devir başlat-ilerlet-bitir (açık çağrılar yeniden yönlendirildi); plan kaydet ve simüle; envanter içe aktar; EN takvim CSV; TR/EN tutanak indirme.
- **Denenemedi (429 sınırı):** çağrı açmanın son adımı (form ve konu tahmini çalışıyor, gönderilmedi), izin silmenin ikinci onayı, kaydedilen planın takip ekranı, devir bittikten sonra indirilen EN tutanak. TR takvim CSV'si indirilmedi.
