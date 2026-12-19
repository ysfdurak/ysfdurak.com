# Yusuf'un yapacakları (yalnız açık işler)

Bu dosya Yusuf'un kendi hesabında ya da bilgisayarında yapması gereken, **hâlâ açık** işleri tutar. Biten iş satırıyla birlikte silinir; tarih ve geçmiş git'te kalır. Claude yeni bir iş verdiğinde buraya ekler, bittiğini gördüğünde siler. Son temizlik: 19 Aralık 2026 (Kasım'dan beri biriken listeden; biten ve yerini yeni karara bırakan maddeler çıkarıldı).

**Kendiliğinden güncellenen kısımlar (19 Aralık 2026'dan beri):** Açık PR listesi elle yazılmaz; GitHub'dan günde altı kez ve her `pr.sh birlestir`'den hemen sonra baştan üretilir. Satır sonunda `<!-- oto: … -->` işareti olan madde, iş bitince (depo açılınca, iş akışı başarılı çalışınca, PR kapanınca) listeden kendiliğinden düşer. İşaretsiz maddeleri makine göremez; onlar elle silinir. İşaret biçimi ve kurallar: `scripts/yapilacaklar-kural.mjs`.

**Durumu doğrulanmadı** işaretli maddeler eski listede açık görünüyordu ama bitip bitmediğini Claude kontrol edemedi. Bittiyse "bitti" demen yeter.

## 1. Acil

Şu an acil iş yok. (İstatistik gece arşivi 19 Aralık'ta jeton yenilenince çalıştı: `RAPOR.md` ve `veri/` oluştu.)

## 2. GitHub

<!-- oto:pr-listesi başla -->
- **Açık PR'lar (8)**: birleştir ya da kapat. Eskiden yeniye; liste GitHub'dan kendiliğinden üretilir, elle yazma.
  - [butce-sapmasi-rapor-otomasyonu #47](https://github.com/ysfdurak/butce-sapmasi-rapor-otomasyonu/pull/47) · Kaynak dosyaları önizlemesi ve Excel'de aç · 15 Ara
  - [butce-sapmasi-rapor-otomasyonu #48](https://github.com/ysfdurak/butce-sapmasi-rapor-otomasyonu/pull/48) · Tanımlar ekranı: farklı şirket program içinde tanıtılır · 15 Ara
  - [aday_atolyesi #69](https://github.com/ysfdurak/aday_atolyesi/pull/69) · Güvenlik yaması: semver 6.3.2 · 17 Ara
  - [ysfdurak.com #430](https://github.com/ysfdurak/ysfdurak.com/pull/430) · İş izleme: 403'te çökme, jeton izinleri · 19 Ara
  - [ysfdurak.com #448](https://github.com/ysfdurak/ysfdurak.com/pull/448) · Yapılacaklar: GitHub ile eşitlendi · 19 Ara
  - [ysfdurak.com #450](https://github.com/ysfdurak/ysfdurak.com/pull/450) · Kör testte konuşulacak açık sorular · 19 Ara
  - Dependabot (Claude önce bakabilir):
    - [nabiz-analiz #19](https://github.com/ysfdurak/nabiz-analiz/pull/19) · Bump fastapi from 0.165.2 to 0.168.0 · 16 Ara
    - [nabiz-analiz #20](https://github.com/ysfdurak/nabiz-analiz/pull/20) · Bump uvicorn from 0.55.0 to 0.56.0 · 16 Ara
- Açık PR'larına bakılamayan depolar: istatistik, unite-atolyesi, warehouse-decision-lab (gizli depo ise IZLEME_TOKEN'a "Pull requests: Read" izni gerekir).
<!-- oto:pr-listesi bitti -->
- **Otopano deposu yok:** https://github.com/new → ad `otopano`, Public, boş. Sonra Claude'a "otopano gönder" de (kod 1 Aralık'tan beri zip'te bekliyor). <!-- oto: depo ysfdurak/otopano -->
- **İngilizce Atölyesi kurum paketi:** https://github.com/ysfdurak/ingilizce-ogrenme-atolyesi/actions/workflows/kurum-paketi.yml → Run workflow (main). <!-- oto: calisma ysfdurak/ingilizce-ogrenme-atolyesi kurum-paketi.yml sonra=2026-12-01 -->

## 3. Sunucu (VPS)

SSH ile bağlan, sonra:

```bash
cd ~/ysfdurak.com && git pull
bash sunucu/kurulum-destek.sh   # 18 Aralık: yetki + üst çubuk
bash sunucu/kurulum-olcum.sh    # 19 Aralık: indirme tıklaması sayacı (olcum.js 11, PR birleşince)
```

## 4. Hesap ve servis ayarları

- **Yandex Webmaster:** https://webmaster.yandex.com → site ekle `https://ysfdurak.com` → DNS TXT doğrulaması (Cloudflare → DNS → Add record, Type TXT, Yandex'in verdiği değer) → Sitemap: `https://ysfdurak.com/sitemap-index.xml`.
- **Upwork:** Starter Connects paketi kart reddi yüzünden alınamadı; başka kartla ya da bankadan yurt dışı işlem iznini açıp yeniden dene: https://www.upwork.com/nx/plans/connects/ . Profil metinleri güncellenirken Claude'la birlikte yerleştirilecek.
- **Paylaşımlar** (taslaklar Docs'ta hazır): LinkedIn TR → r/PowerBI → r/SQL; awesome-mcp-servers PR'ı birleşince r/mcp ve LinkedIn EN.
- **Glama'da Pusula** (acil değil, ~10 dk): bağlayıcı girişsiz araç listesini okuyamadığı için "Unhealthy" görünüyor; https://glama.ai/mcp/servers sayfasında Pusula sunucusunu aç, Claude adım adım eşlik eder.
- **Cloudflare Crawler Hints:** https://dash.cloudflare.com → ysfdurak.com → Caching → Configuration → Crawler Hints: On.
- **Diyalog harcama tavanı** (Kasım'da yarım kalmıştı; durumu doğrulanmadı): https://console.anthropic.com → ayrı çalışma alanı ve aylık tavan → yeni anahtarı sunucuda `~/diyalog/.env`'e yaz, eski anahtarı sil, ntfy konusunu değiştir; sonra `bash ~/ysfdurak.com/sunucu/kurulum-diyalog.sh`.

## 5. Windows bilgisayarda (bilgisayar bağlıyken Claude da yapabilir)

- **Destek:** `AgaAc.cmd` betiğini bir kez çalıştır.
- **Duruş, İş Etüdü, ShiftFlow:** Yardım → Geri bildirim ver; bildirim yerine ulaşıyor mu. **Bütçe** makro 5.10.0 panel düğmesi.
- **Bütçe:** aynı dönem için makro ve Power Query çıktısını üretip sakla (Python çıktısıyla karşılaştırma referansı).
- **Otopano** (depo açılınca): `Otopano.bas` → `Otopano_Kur`; şerit etiketleri, Türkçe/English düğmesi, Otomatik tasarla; `Kur.cmd`.
- **Sorgu Haritası:** `code --install-extension sorgu-haritasi-0.7.0.vsix` ile kur; kendi `.pbix`'ini Sorgu Haritası ve Ölçü Eleği'nde açıp sayıları karşılaştır; şirket bilgisayarında gerçek bir SQL klasörü ve `.pbit`/PBIP ile tarama.
- **Teşvik:** takma adlı gerçek bir haftalık dökümle dene (sütun adı tanınmazsa Claude'a söyle).
- **Kesit Excel:** Türkçe Excel'de pivot gösterim adları (Farkı, % Farkı, Değişen Toplam, Sırala), Ders 9.1/21.10 kitabında `SAYIDEĞERİ` `#AD?` vermiyor mu, Ders 8.10 klasik dizi formülleri, `DEVRİK_DÖNÜŞÜM` ve `VSEÇSTDSAPMAS` adları; bir grafiği PNG indirip sunumda netliğine bak.
- **Kesit İstatistik:** bir defteri Windows'ta Jupyter/VS Code'da `kesit-veri.zip` yanına açıp çalıştır.
- **Kesit Power BI:** ilk yenilemedeki "cyclic reference" (Müşteriler/Hedefler) yeniden çıkıyor mu, izle.

## 6. Telefonda (Android)

- **Pusula** ve **Kıvılcım:** büyük yazı ayarıyla dene. Kıvılcım'ı yeni adresten (https://kivilcim.ysfdurak.com) yeniden kur.
- **Nabız:** kurum girişiyle (GIRIS=kisi) açılan bir kırmızı etiketin Arıza Defteri'ne gerçek kayıt düştüğünü gör.
- **Kalkan:** QR ile bildirim formu, plana dokunma.
- **Zimmet:** basılı bir QR etiketini okutup demo akışı.
- **Termin Olasılığı:** sonuç sayfası; bir Pusula dışa aktarmasına 3 tahmin sütunu ekleyip yükle.
- **İngilizce Atölyesi:** rol oyunu, kamerayla kelime, dinlemede "Doğal ses (deneme)" anlaşılır mı.
- **Kesit Excel:** bir alıştırmayı yalnız dokunarak çöz. **Kesit Python:** yavaş bağlantıda ders açılış beklemesi.
- **Claude'da Termin MCP:** özel bağlayıcı `https://termin.ysfdurak.com/mcp` ekle, "yöntem örneği 30 gün içinde biter mi?" diye sor; eğri açılmalı.

## 7. Uzman ve dış kişi

- **İSG uzmanı:** Kalkan (Fine-Kinney tablosu, 200/70/20 sınırları, kontrol periyotları, "puan düşüşü kanıt ister", "kısmen" sonucunun izlenmesi, akülü transpalet Ek-III); Zimmet (yönetmelik, belge süreleri, kalıcı zimmet tutanağı).
- **Ergonomi uzmanı:** Duruş örnek değerlendirmesi.
- **İK uzmanı:** Aday ölçüt örnek cevapları; tek pozisyon + birkaç anonim teslimle İK uzmanı ve rol uzmanının bağımsız puanlaması.
- **Eğitmen ya da İK:** Diyalog uzman soru seti (`degerlendirme/uzman-seti.json` → `"durum": "onaylandi"`), sonra `ANTHROPIC_API_KEY=... node tools/uzman-karsilastir.js --gercek`.
- **Saha:** bir vardiya amirine Zimmet'in Vardiya ekranını, bir forklift operatörüne kontrol listesini göster.
- **Zaman Etüdü:** aynı kısa videoyu iki kişiye bağımsız ölçtür.
- **Kesit Power BI:** ilk kez kullanan birine "vardiyaya göre toplama süresini karşılaştır" görevi (takıldığı menü, ilk grafiğe süre).
- **SQL erişimi olan biri:** SSMS'te Sorgu Haritası şema sorgusunu çalıştırıp çıktıyı paylaşsın.
- **Hukuk:** site ve Diyalog gizlilik sayfaları (KVKK şablonları kurumların kararı, 18 Aralık).

## 8. Karar bekleyen

- Ortak çatı sırası ve alan haritası (öneri: içe aktarma → sayı alanı → ortak arayüz parçaları → tarih/saat; sonra MCP ve yetki). Onay verilirse Claude alan haritasını doldurur.
- Sitedeki indirme düğmesine tıklanma ölçüme eklensin mi (organik indirmeyi kesin ayırmak için).
- Kalkan ve Zimmet uzman onayı beklenmeden "kurallar örnek" etiketiyle mi kalsın.
- Kalkan/Zimmet/Nabız/Emanet/Arıza'da demo varsayılanı kapalıya çevrilsin mi (önce VPS `.env` ve gece yük testine demo açık ayarı).
- WDL: menü 5–6 kalem, 27 davranış kuralı, CI performans bütçesi. Nabız Analiz cümleleri `X-Dil` okusun mu.
- Sorter Studio deposu açılsın mı (Ö-021). Vite eklentisi 2 geçişi (`docs/VITE_EKLENTISI_2.md`, Aday).
- Kesit uygulamalarına ortak ölçüm eklensin mi ("dış bağımlılık yok" ilkesi).
- Her proje için bitiş kararı: bitir, dondur ya da rafa kaldır (19 Aralık; ölçüt kalıbı konuşulacak).

## 9. İsteğe bağlı

- Turnstile (demo kötüye kullanılırsa): Cloudflare → Turnstile → site anahtarı; Claude formlara ekler.
- İvme kurum kitine haber adresi: `KURULUM_HABER_URL` (ntfy).
- Nabız ve Arıza'yı bir iPhone'da birine denetmek.
- Office Türkçe dil paketi bilgisayarda kurulu duruyor: Ayarlar → Uygulamalar'dan kaldırılabilir. `D:\İndirilenler\claude-test` klasörü silinebilir.
