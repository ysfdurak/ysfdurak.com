# Yusuf'un yapacakları (yalnız açık işler)

Bu dosya Yusuf'un kendi hesabında ya da bilgisayarında yapması gereken, **hâlâ açık** işleri tutar. Biten iş satırıyla birlikte silinir; tarih ve geçmiş git'te kalır. Claude yeni bir iş verdiğinde buraya ekler, bittiğini gördüğünde siler. Son temizlik: 22 Aralık 2026 (Kasım'dan beri biriken listeden; biten ve yerini yeni karara bırakan maddeler çıkarıldı).

**Güncel hâli her zaman canlı liste issue'sunda:** https://github.com/ysfdurak/ysfdurak.com/issues?q=is%3Aopen+label%3Ayapilacaklar . Açık PR listesi elle yazılmaz; GitHub'dan günde altı kez ve her `pr.sh birlestir`'den hemen sonra baştan üretilip oraya yazılır (bu dosyadaki PR bloğu eskiyebilir). Satır sonunda `<!-- oto: … -->` işareti olan madde, iş bitince (depo açılınca, iş akışı başarılı çalışınca, PR kapanınca) listeden kendiliğinden düşer. İşaretsiz maddeleri makine göremez; onlar elle silinir. İşaret biçimi ve kurallar: `scripts/yapilacaklar-kural.mjs`.

**Durumu doğrulanmadı** işaretli maddeler eski listede açık görünüyordu ama bitip bitmediğini Claude kontrol edemedi. Bittiyse "bitti" demen yeter.

## 1. Acil

Şu an acil iş yok. (İstatistik gece arşivi 19 Aralık'ta jeton yenilenince çalıştı: `RAPOR.md` ve `veri/` oluştu.)

- **GitHub faturası:** özel depoda (`sorter-studio`) testler başlamıyor; GitHub "son ödeme alınamadı ya da harcama sınırı doldu" diyor. Bak: https://github.com/settings/billing. Açık depolar etkilenmiyor.

## 2. GitHub

<!-- oto:pr-listesi başla -->
- Açık PR listesi ilk eşitlemede buraya yazılır.
<!-- oto:pr-listesi bitti -->

## 3. Sunucu (VPS)


- **Yedek alarmı** (PR birleşince; yedek ve nöbetçi betikleri elle kurulur):
  ```bash
  ssh ysf
  cd ~/ysfdurak.com && git pull
  sudo install -m 755 sunucu/yedek.sh /usr/local/bin/ysf-yedek
  sudo install -m 755 sunucu/nobetci.sh /usr/local/bin/ysf-nobetci
  sudo ysf-yedek; cat /var/backups/postgres/son-durum.tsv
  ```
  Beklenen: her satırda `tamam`. `hata` yazan satırı Claude'a gönder.

Öteki kurulumlar kendiliğinden (`ysf-guncelle`, 21 Aralık 2026): birleşen değişiklik 5 dakika içinde kurulur, sonucu telefona gelir.

## 4. Hesap ve servis ayarları

- **Otopano yayını:** https://dash.cloudflare.com/?to=/:account/workers-and-pages/create → Import a repository → `ysfdurak/otopano` → Build command `node tools/yayin.mjs`, Deploy command `npx wrangler deploy` → Deploy. Adres: https://otopano.ysfdurak.com
- **Yandex Webmaster:** https://webmaster.yandex.com → site ekle `https://ysfdurak.com` → DNS TXT doğrulaması (Cloudflare → DNS → Add record, Type TXT, Yandex'in verdiği değer) → Sitemap: `https://ysfdurak.com/sitemap-index.xml`.
- **Paylaşımlar** (taslaklar Docs'ta hazır): LinkedIn TR → r/PowerBI → r/SQL; awesome-mcp-servers PR'ı birleşince r/mcp ve LinkedIn EN.
- **Glama'da Pusula** (acil değil, ~10 dk): bağlayıcı girişsiz araç listesini okuyamadığı için "Unhealthy" görünüyor; https://glama.ai/mcp/servers sayfasında Pusula sunucusunu aç, Claude adım adım eşlik eder.

## 5. Windows bilgisayarda (bilgisayar bağlıyken Claude da yapabilir)

- **ShiftFlow, düzeltilmiş İngilizce pencereler** (acil değil): #65 birleşince ana dalın Windows paketini indir: https://github.com/ysfdurak/ShiftFlow/actions/workflows/windows.yml?query=branch%3Amain → en üstteki koşu → Artifacts → `ShiftFlow-windows`. Claude dili İngilizceye alıp "Create report" pencerelerine bakar. İlk deneme (24 Aralık) sayılarda ve Excel'de doğru çıktı.
- **ShiftFlow, hazır rapor önerisi:** aynı paketle kendi Excel'ini aç; kutudaki "Kur ve Excel'e aktar" özet dosyasını yazmalı (#67 birleşince).
- **Video İş Etüdü 2.8.0:** `docs/WINDOWS_KONTROL_LISTESI.md` içindeki v2.7.5 ve v2.8.0 satırları. 2.7.5 paketi hazır; 2.8.0 #76 birleşip sürüm yayımlanınca: https://github.com/ysfdurak/video-zaman-etudu/releases
- **Duruş 2.0.17:** üstüne kur; eski kayıtlar ve fotoğraflar yerinde mi (en son 2.0.14 denendi, fotoğrafların yeri 2.0.16'da değişti): https://github.com/ysfdurak/durus-ergonomi/releases/latest
- **Otopano eklentisi 1.1.0:** "Diğer araçlar" grubunda "1.1.0 - 24.12.2026" yazısı; DÜŞEYARA ve ÇAPRAZARA ile gelen tarih tarih görünür.
- **Destek Merkezi 1.10.0:** Windows paketi yayımlanınca aç; son yayın 1.9.0. Yayın: https://github.com/ysfdurak/destek-merkezi/actions/workflows/surum.yml → Run workflow.

## 6. Telefonda (Android)

- **Pusula** ve **Kıvılcım:** büyük yazı ayarıyla dene. Kıvılcım'ı yeni adresten (https://kivilcim.ysfdurak.com) yeniden kur.
- **Nabız:** kurum girişiyle (GIRIS=kisi) açılan bir kırmızı etiketin Arıza Defteri'ne gerçek kayıt düştüğünü gör.
- **Kalkan:** QR ile bildirim formu, plana dokunma.
- **Kalkan kör testi:** Nabız ve Arıza Defteri'nden sonraki proje; https://kalkan.ysfdurak.com adresini yardım okumadan rol rol dene, takıldığın yerleri yaz.
- **Zimmet:** basılı bir QR etiketini okutup demo akışı.
- **Termin Olasılığı:** sonuç sayfası; bir Pusula dışa aktarmasına 3 tahmin sütunu ekleyip yükle.
- **İngilizce Atölyesi:** rol oyunu, kamerayla kelime, dinlemede "Doğal ses (deneme)" anlaşılır mı.
- **Rapor Çantası:** https://ysfdurak.com/tr/rapor-cantasi/ adresini Chrome'da aç; "Ana ekrana ekle" düğmesi çıkıyor ve eklenen simge açılıyor mu (gerçek telefonda denenmedi).
- **Kesit Excel:** bir alıştırmayı yalnız dokunarak çöz. **Kesit Python:** yavaş bağlantıda ders açılış beklemesi.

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

- İki rehber yazılsın mı: "Power BI'da kullanılmayan measure nasıl bulunur?" (→ Measure Sieve) ve "Excel raporunun toplamı neden değişti?" (→ Kıyas). Rapor Çantası'na bağlanacak; onay gelince Claude yazar.
- İvme kazanç kontrolünde sonuç "azaldı" ya da "kayboldu" çıkınca müdüre haber gitsin mi? Şu an yalnız kayda ve rapora yazılıyor.
- Otopano, ShiftFlow ve Bütçe Sapması artışı iyi ya da kötü renkle mi gösteriyor (bütçede artış kötüdür), ShiftFlow sıra numarasını anahtar sanıyor mu: Kıyas'ta çıkan hatalar bu üçünde denenmedi. "Bak" denirse Claude yapar.
- 21 Aralık proje raporunda (https://claude.ai/artifact/Xwv1g7mgcxa28EjEZuHCKL) iki eski cümle var: Kesit Python'un dış adrese bağımlılığı ve nginx düzeltmesi. Rapor yeniden kullanılacaksa Claude günceller.
- Rota'da Yordam, Damla ve Tatbikat için "Kapsam belgesi hazırlandı" yazıyor ama belge bulunamadı (23 Aralık): not "Fikir aşamasında" olarak düzeltilsin mi? Onay gelince Claude yapar.
- Ortak çatı sırası ve alan haritası (öneri: içe aktarma → sayı alanı → ortak arayüz parçaları → tarih/saat; sonra MCP ve yetki). Onay verilirse Claude alan haritasını doldurur.
- Duruş: tarayıcı deposu yaklaşık 520 fotoğraflı kayıtta doluyor (önceden uyarıyor, kayıt kaybolmuyor). Küçük resimler de büyük depoya taşınsın mı?
- Otopano: girintili ad, öğretim yılı, gösterge tablosu ve saat süresi eklentiye de gelsin mi, yoksa tarayıcıya özgü mü kalsın?
- Fine-Kinney rehberi örnek tablosunda B (alçak paletten koli) satırının şiddeti: 7 (iş günü kaybı) mı, 3 (hafif) mi? Şu an 6×10×7 = 420. https://ysfdurak.com/tr/rehber/fine-kinney-risk-analizi/#risk-analizi-örneği-aynı-depo-iki-yöntem
- Sitedeki indirme düğmesine tıklanma ölçüme eklensin mi (organik indirmeyi kesin ayırmak için).
- Kalkan ve Zimmet uzman onayı beklenmeden "kurallar örnek" etiketiyle mi kalsın.
- Kalkan/Zimmet/Nabız/Emanet/Arıza'da demo varsayılanı kapalıya çevrilsin mi (önce VPS `.env` ve gece yük testine demo açık ayarı).
- WDL: menü 5–6 kalem, 27 davranış kuralı, CI performans bütçesi. Nabız Analiz cümleleri `X-Dil` okusun mu.
- Arıza Defteri ve Nabız (kör testler bitince): site kartları, tanıtım videoları ve İngilizce sürüm; "gördüm" işaretinin sunucuda tutulması (giriş gerekir); ana veri değişikliğinin Nabız'a anında bildirimi (şu an en geç 1 saat).
- Vite eklentisi 2 geçişi (`docs/VITE_EKLENTISI_2.md`, Aday).
- Kesit uygulamalarına ortak ölçüm eklensin mi ("dış bağımlılık yok" ilkesi).
- Her proje için bitiş kararı: bitir, dondur ya da rafa kaldır (19 Aralık; ölçüt kalıbı konuşulacak).

## 9. İsteğe bağlı

- Turnstile (demo kötüye kullanılırsa): Cloudflare → Turnstile → site anahtarı; Claude formlara ekler.
- İvme kurum kitine haber adresi: `KURULUM_HABER_URL` (ntfy).
- Nabız ve Arıza'yı bir iPhone'da birine denetmek.
- Office Türkçe dil paketi bilgisayarda kurulu duruyor: Ayarlar → Uygulamalar'dan kaldırılabilir. `D:\İndirilenler\claude-test` ve `D:\İndirilenler\claude_win_test` klasörleri silinebilir (ikincisinde eski Otopano eklentisinin yedeği `Otopano_onceki.xlam` var). Video İş Etüdü'ndeki `E-01 gercek-etiketleme` ve `E-02 kaldirma_1` etütleri, Duruş'taki "Claude test (silinebilir)" kaydı Claude'un denemesidir, silinebilir.
