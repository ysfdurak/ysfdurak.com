<!-- bolum: Arayüz -->
### İngilizce arayüzde açılmayan pencereler Türkçe kalıyordu (tekrar)
**Etiket:** proje=ShiftFlow, butce-sapmasi-rapor-otomasyonu, otopano · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=masaustu, statik
**Nerede:** ShiftFlow "Rapor oluştur" pencereleri, gerçek Windows, İngilizce (24 Aralık 2026)
**Ne oldu:** Rapor ve Excel çıktısı İngilizceydi; kaynak denetiminde "Yeniden tara", posta ayarında "Gizli:" ve "Vardiya", klasörde "ShiftFlow Raporları" Türkçe kaldı. Kaynak kod taranınca yüzden çok iletinin karşılığı olmadığı görüldü.
**Kök neden:** Bir gün önce genişletilen tarama yine yalnız açtığı pencereyi görüyordu. Sözlükteki bazı anahtarlar da hiç eşleşmiyordu: "30 gün" yazılmış, program sayıyı {n} yapıyordu; "07:00'de" içindeki kesme işareti tırnak sayılıyordu.
**Nasıl yakalandı:** İngilizce örnek akış Windows paketinde raporun sonuna kadar götürüldü.
**Düzeltme:** ShiftFlow #65: iletiler çevrildi, tırnaksız ad için sözlük kuralı eklendi, kullanıcının sütun adı iletide çevrilmez oldu.
**Kural:** Ekranı gezen dil taraması tek başına yetmez; kaynak koddaki her metin pencere açılmadan sözlükten geçirilir ve sözlükte hiç eşleşmeyen anahtar hata sayılır.
**Koruma:** `ShiftFlow/tests/test_dil_statik.py` (kaynak kodu okur; eski kodda 345 bulgu) ve `ShiftFlow/tests/test_ui_dil_tarama.py` (rapor pencereleri, tablo başlığı ve hücreleri eklendi); her PR'da.
**Türdeş:** Türkçe metni sözlükle çeviren öbür iki projede de vardı: Bütçe'de dosya tanıtma ekranının 21 iletisi (#74, denetim 10 yerine 18 Python dosyasını okuyor), Otopano'da yüzdeli grafik yazıları ve araç iletileri (#27, `html/test/ingilizce.js`). Anahtar tabanlı projelerde eksik karşılığı `i18n_kontrol.py` zaten yakalıyor.
**Anahtar:** İngilizce, Türkçe kalan, dil taraması, sözlük, kaynak kod, ShiftFlow, Bütçe, Otopano
