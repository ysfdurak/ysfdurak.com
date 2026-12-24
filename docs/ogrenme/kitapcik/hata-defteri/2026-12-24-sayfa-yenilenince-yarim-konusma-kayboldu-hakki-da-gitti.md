<!-- bolum: Ürün ve iş mantığı -->
### Sayfa yenilenince yarım konuşma kayboldu, hakkı da gitti
**Etiket:** proje=diyalog-atolyesi · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** diyalog-atolyesi · `web/app.js` (24 Aralık 2026)
**Ne oldu:** Soru sorulmuş oturumda sayfa yenilenince ana ekrana dönüldü; devam yolu yoktu. Sunucu oturumu 45 dakika tutuyordu.
**Kök neden:** Oturum kimliği yalnız sayfanın belleğindeydi. Kapanma uyarısı var diye yenilemenin çözüldüğü sanılmıştı; telefonda sekme bellekten atılınca uyarı çıkmaz.
**Nasıl yakalandı:** Hoyrat kullanım denetimi.
**Düzeltme:** Sekmede yalnız kimlik tutulur (sessionStorage), konuşma `/api/oturum/devam` ile sunucudan alınır; ana sayfada "Yarım kalan konuşmana dön". Değerlendirme sırasında yenilenirse rapor açılır. Yan etki (CI yakaladı): Hak düşmeden çıkışta onayı kaldırınca, yazılmış ama gönderilmemiş soru sessizce siliniyordu; ortak ekran testinin "taslak" bölümü kırmızı oldu, gönderilmemiş yazı varken yine soruluyor.
**Kural:** Kullanıcının hakkını ya da emeğini harcayan her akış sayfa yenilemesinden sağ çıkar; uyarı kutusu bunun yerine geçmez.
**Koruma:** `tests/tarayici/yarim_test.py` (CI), `tests/sunucu.test.js` ("DIY-04")
**Türdeş:** Depo içinde rapor ekranına bakıldı: tamamlanan rapor yenilenince ana sayfaya dönülür, skor kayıtlıdır (değiştirilmedi).
**Anahtar:** yenileme, sekme, telefon, sessionStorage, yarım iş, oturum
