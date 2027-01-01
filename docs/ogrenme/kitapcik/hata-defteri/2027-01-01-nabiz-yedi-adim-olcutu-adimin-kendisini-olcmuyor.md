<!-- bolum: Ürün ve iş mantığı -->
### Nabız: 7 adım ekranı adımı değil, elde bulunan kaydı ölçüyor
**Etiket:** proje=nabiz · tarih=2027-01-01 · ciddiyet=orta · bulan=kor-test-saha · uygulanir=vps
**Nerede:** `src/cekirdek/olgunluk.js` (ölçütler), `web/app.js` › `olgunlukSayfasi`
**Ne oldu:** Ekran "Forklift 3. adımda" diyor. Kullanıcı doğruluğundan emin olamadı. Adımların adı ve sırası TPM kaynaklarıyla uyuyor, ama geçme ölçütleri adımın konusunu ölçmüyor: 2. adım (kirlilik kaynakları) beyaz etiketlerin zamanında kapanmasıyla, 3. adım (temizlik ve kontrol standardı) hızlı kontrol oranıyla geçiliyor.
**Kök neden:** Ölçüt, adımın ne istediğinden değil uygulamada hangi kaydın bulunduğundan türetilmiş. Kaynaklarda adım, sahada yapılan denetimle geçilir.
**Nasıl yakalandı:** Kullanıcının kör testi (alan bilgisi), ardından kaynak taraması.
**Düzeltme:** Henüz yok. Ekranın kalkması ya da denetim kaydına çevrilmesi kör testin sonunda kullanıcıyla kararlaştırılacak.
**Kural:** Bilinen bir yöntemin adıyla gösterilen sonuç, o yöntemin kendi ölçütüyle hesaplanır; eldeki veri yetmiyorsa yöntem adı kullanılmaz, gösterge kendi adıyla verilir.
**Koruma:** yok: yönteme uygunluk kodla ölçülemez; kural soruları kör testte kaynakla birlikte kullanıcıya sorulur.
**Türdeş:** yok: 7 adım hesabı yalnız Nabız'da var; öteki vps projelerinde olgunluk adımı hesaplayan kod bulunmadı (`grep -rlE "olgunluk|otonom bak"`, eşleşen Nabız Analiz ve Arıza Defteri dosyalarında adım hesabı yok)
**Anahtar:** Nabız, 7 adım, otonom bakım, TPM, olgunluk, denetim, ölçüt
