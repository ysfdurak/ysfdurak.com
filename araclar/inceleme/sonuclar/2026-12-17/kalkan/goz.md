# Kalkan · ilk kez gören gözüyle aday bulgular

Yalnız ekran görüntülerine bakıldı (tel-* ve pc-*, tamamı açıldı). Bunlar doğrulanmış arıza değil, aday listesidir.

1. **3 ay içinde istenen ölçüm "Zamanında" görünüyor**
   - Görsel: pc-uzman-kontroller-2, tel-uzman-kontroller-4
   - Ne gördüm: Şarj istasyonları panosu (EP-02) 21.08.2026'da "Kısmen uygun", "3 ay içinde yeniden ölçüm önerildi". Süre 21.11.2026'da dolmuş (ekran tarihi 17.12.2026). Durum yeşil "Zamanında", sonraki tarih 21.08.2027. Benzer: "Onarım sonrası yeniden muayene" denen Forklift 7'nin sonraki tarihi 03.12.2027.
   - Etkisi: Elektrik riski yeşil görünür; panodaki "2 sorunlu kontrol" eksik kalabilir. Telefonda bulgu metni de ekran dışında.
   - Öneri: Kısmen uygun/uygunsuz sonuçta ayrı "yeniden kontrol tarihi" istensin, durum ondan hesaplansın.
   - Güven: yüksek (çelişki ekranda).

2. **"Bildirimim ne oldu?" ekranında "null" yazıyor**
   - Görsel: tel-calisan-takip, pc-calisan-takip
   - Ne gördüm: Sorgu kartının altında çıplak "null".
   - Etkisi: Çalışan bozuk sanır ya da bildiriminin kaybolduğunu düşünür.
   - Öneri: Sorgudan önce boş kalsın; kod bulunamazsa açık bir cümle yazılsın.
   - Güven: yüksek.

3. **Aynı eşik bir riskte uyarı veriyor, ötekinde vermiyor**
   - Görsel: pc-uzman-riskler, pc-uzman-masa-2
   - Ne gördüm: Bildirim (90 gün) sütununda R-01, R-07 ve R-04 üçü de 3. R-01 "eşik 3" gerekçesiyle kuyrukta. R-07 (120) hiç işaretli değil; R-04 kuyrukta ama gerekçesi yalnız raf kontrolü.
   - Etkisi: Uzman kurala güvenemez, hidrojen riski gözden kaçabilir.
   - Öneri: Kural doğrulansın. Sütun saha bulgularını da sayıyorsa ya da kural başkaysa ekranda yazılsın.
   - Güven: sayı farkı yüksek, nedeni bilinmiyor.

4. **Esaslı 4 riskin 2'sinde açık DÖF yok ve bu öne çıkmıyor**
   - Görsel: tel/pc-mudur-pano-1, pc-uzman-risk-R-01-1
   - Ne gördüm: R-01 (270, "Kısa sürede önlem") ve R-02 (240) için "açık DÖF yok" yalnız küçük gri yazı. Özet cümlede ve altı sayıda yok; R-02 kuyrukta da değil.
   - Etkisi: Müdürün asıl kararı (sahipsiz yüksek risk) kaçar.
   - Öneri: "Faaliyeti olmayan esaslı risk: 2" özetin başına konsun.
   - Güven: yüksek.

5. **Hazır not, "Önlem gerekmiyor, kapat" ile çelişiyor**
   - Görsel: tel-uzman-masa-1, pc-uzman-masa-1
   - Ne gördüm: Not kutusu "İncelendi, risk kaydına kanıt olarak eklendi. Teşekkürler." ile dolu; kapatma düğmesi aynı kutunun altında. Üstte "gerekçeyle kapat" deniyor.
   - Etkisi: Bildirene yanlış bilgi gidebilir.
   - Öneri: Kapatmada kutu boşalsın ve gerekçe zorunlu olsun.
   - Güven: orta (basınca ne olduğu görünmüyor).

6. **Telefonda tabloların asıl sütunları ekran dışında**
   - Görsel: tel-uzman-riskler-1/-2, tel-uzman-kontroller-2/-3/-4, tel-uzman-denetim
   - Ne gördüm: Puan "270" yarım; Durum ve Bildirim görünmüyor. Kontrollerde "Süresi geçti · 32" kesik; son/sonraki tarih ve bağlı risk yok. Kaydırma ipucu yok.
   - Etkisi: Sahada risk ve süre okunamaz.
   - Öneri: Telefonda satır yerine kart: ad, puan/durum, tarih. Yeşil 26 ekipman kapalı gelsin.
   - Güven: yüksek.

7. **Amirin DÖF ekranı menüde yok; "Bugün"deki diğer işler orada bitirilemiyor**
   - Görsel: tel/pc-amir-dof-1, tel-amir-bugun-1/-3
   - Ne gördüm: Amir menüsünde DÖF yok, DÖF sayfasında hiçbir sekme seçili değil. Bugün'de D-004, D-006, D-007 var ama "İş bitti" yalnız DÖF sayfasında. İlk kart D-008 de amirden iş istemiyor, onay bekliyor.
   - Etkisi: İşi bitiren amir nereden göndereceğini bulamaz.
   - Öneri: DÖF menüye eklensin ya da "İş bitti" Bugün'e konsun; onay bekleyenler alta insin.
   - Güven: orta-yüksek (D- bağlantısı götürüyor olabilir).

8. **Aynı 11 görsel her soruda; "önce" ve "sonra" karışık**
   - Görsel: tel-calisan-bildir-1/-2, tel-amir-dof-1…-4, tel-uzman-kontroller-1
   - Ne gördüm: Çalışana tehlike bildirirken "Önü açık acil çıkış", "Yenilenmiş şarj kablosu"; amire "sonra" için "Darbe almış raf", "Yıpranmış kablo" sunuluyor. Amir DÖF sayfasında ızgara 4 kez açık.
   - Etkisi: Yanlış kanıt seçilir; Gönder düğmesi çok aşağıda kalır.
   - Öneri: Soruya göre 3-4 görsel; ızgara dokununca açılsın.
   - Güven: yüksek; bölümlerin açık hâli çekimden olabilir.

9. **Kanıt çizimi bazı bildirimlerle uyuşmuyor**
   - Görsel: tel-uzman-masa-2, pc-uzman-masa-1
   - Ne gördüm: B-0102 "eldiven banda takıldı" diyor, çizim "Düzenlenmiş alan" (düzgün koliler, atık kutusu). B-0104 rulo stoğu diyor, çizim yerdeki streç atığı.
   - Etkisi: Yazısız bakan ağır olayı sorunsuz sanır.
   - Öneri: Bant/sorter çizimi eklensin ya da kanıt boş bırakılsın.
   - Güven: yüksek.

10. **Kontrol formu kusurlu forklift için "Uygun" seçili açılıyor**
    - Görsel: tel-uzman-kontroller-1, pc-uzman-kontroller-1
    - Ne gördüm: Ekipman "Forklift 7 · Uygunsuz", sonuç "Uygun", tarih bugün hazır.
    - Etkisi: Dalgın bir kayıt, arızalı forklifti uygun gösterebilir.
    - Öneri: Ekipman ve sonuç "Seç" ile başlasın.
    - Güven: orta (başka zorunlu alan kaydı durdurabilir).

11. **Haritada uygunsuz Forklift 7 yok**
    - Görsel: pc-uzman-harita, tel-uzman-harita
    - Ne gördüm: 17 kare var, listede 29 ekipman. Fark 8 forklift + 4 reach truck ile aynı. Tek kırmızı kare raf bloğu; pano ise 2 sorunlu kontrol diyor. R3'te iki nokta üst üste biniyor.
    - Etkisi: Toplama alanı sorunsuz ekipmanlı görünür.
    - Öneri: "Gezici ekipman haritada yok: 1 uygunsuz" notu; üst üste noktalara sayı.
    - Güven: yüksek (nedeni tahmin).

12. **Panoda "Açık faaliyetler" altında "Kapandı"**
    - Görsel: tel-mudur-pano-2, pc-mudur-pano-1
    - Ne gördüm: D-005 yeşil "Kapandı" etiketiyle açık listede; gri not açıklıyor. Aynı iş DÖF sayfasında "Kapandı (4)" içinde.
    - Etkisi: Açık iş 4 mü 5 mi belirsiz.
    - Öneri: Ayrı "30. gün fotoğrafı bekleniyor" durumu.
    - Güven: yüksek.

13. **Bir şeyin birkaç adı, benzer adda farklı şeyler**
    - Görsel: tel-calisan-bildir-2, tel-amir-bugun-1/-2, tel-amir-dof-2, tel-uzman-denetim
    - Ne gördüm: DÖF/faaliyet (açılışta kısaltma açıklanmıyor), "Doğrulama bekliyor"/"Onay bekliyor", "Bulgu / bildirim"/"Saha turu bulgusu aç". "Geri bildirim ver" (uygulama için) çalışanın "Bildir"ine benziyor. "Denetim kaydı" İSG denetimi gibi okunuyor ama işlem geçmişi. Amire "düzen skoru" deniyor, ekranlarda skor yok.
    - Etkisi: Çalışan tehlikeyi yanlış yere yazabilir.
    - Öneri: Tek ad; "Uygulama hakkında görüş", "İşlem geçmişi"; DÖF ilk yerde açılsın.
    - Güven: orta-yüksek.

14. **Eldivenle dokunma ve telefonun üst alanı**
    - Görsel: tel-calisan-bildir-1/-2, tüm tel-*
    - Ne gördüm: "Ne oldu?" düğmeleri yaklaşık 36 px ve sık, isim kutucuğu çok küçük, plandaki R1-R4 ve "Çıkış" okunmayacak kadar ufak. Menü ve sarı bant ilk 155-190 pikseli alıyor, başlık banda yapışık.
    - Etkisi: Yanlış seçim, form aşağı itiliyor.
    - Öneri: En az 48 px hedef, tek satır bant, büyük konum düğmeleri.
    - Güven: ölçü orta-yüksek; başlığın yapışması çekim etkisi olabilir.

15. **Açılışta rol seçilmeden uzman menüsü geliyor; örnekler yalnız depo**
    - Görsel: tel-acilis, pc-acilis, tel-calisan-bildir-1
    - Ne gördüm: "Kimin gözünden?" sorulurken rol "İSG uzmanı" ve 6 menü hazır. Kartlarda ok/düğme yok. Bölgeler, örnekler ve görseller depoya ait; tehlike türleri genel.
    - Etkisi: İlk adım belirsiz; başka sektörden gelen "bana göre değil" diyebilir.
    - Öneri: Rol seçilene dek menü gizlensin, "Çalışan olarak başla" düğmesi; bölge ve örneklerin değişebildiği tek cümleyle yazılsın.
    - Güven: orta; depo örneği demo için sorun olmayabilir.

## Kaldırılsa asıl iş aksamaz (aday)
Panodaki açık gelen ay tablosu (grafik yeter), sıfırlarla dolu 5S satırları, risk kuyruğunda hem bağlantı hem "Risk kartını aç", özet cümle ile altı sayının tekrarı, her sayfadaki iki satır alt not.

## Bulgu saymadım
- 12/17/2026 tarih biçimi tarayıcı dilinden olabilir.
- Denetim kaydında tek satır olması demo verisindendir.
- Tutan sayılar: aylık tablo toplamı 104 (39+14+51) denetim kaydıyla aynı; 8 DÖF = 2+1+1+4; 5 gözden geçirilecek risk üç ekranda aynı.
