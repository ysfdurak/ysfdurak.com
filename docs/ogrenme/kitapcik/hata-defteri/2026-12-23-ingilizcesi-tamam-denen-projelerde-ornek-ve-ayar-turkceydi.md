<!-- bolum: Belge ve içerik doğruluğu -->
### "İngilizcesi tamam" denen projelerde örnek veri ve ayar dosyası Türkçeydi
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2026-12-23 · ciddiyet=yuksek · bulan=kullanici · uygulanir=hepsi
**Nerede:** Bütçe Sapma 5.10.6 (ayar dosyası, makronun panel sayfaları, Power Query şablonu), ShiftFlow 3.15.0 (örnek akış), Zimmet, İvme, Emanet, Destek ve Pusula'da tek tek metinler (23 Aralık 2026)
**Ne oldu:** Claude İngilizce sürümleri denedi ve tamam dedi. Kullanıcı bakınca rapor yarı Türkçe çıktı, ayar kısmının çoğu Türkçeydi. ShiftFlow'un İngilizce demosu "Pivot: rows [Bölge]" gösteriyordu.
**Kök neden:** Testler başlığa, sayıya ve sözlük doluluğuna bakıyordu. Örnek veri "veridir, çevrilmez" diye dışarıda bırakılmıştı; oysa ürünü İngilizce deneyen kişinin gördüğü ilk şey odur.
**Nasıl yakalandı:** Kullanıcı gerçek raporu açınca. Sonra bütün İngilizce ekranları ve indirilen dosyaları tarayan test 20 depoda koşuldu; ShiftFlow'da 80 metin çıktı.
**Düzeltme:** Örnek veri ve ayar dosyası iki dilde; Python, makro ve Power Query iki dildeki ayarı okur. Küçük kalıntılar her projenin "Uçtan uca iki dil kontrolü" PR'ında çevrildi (ysfdurak.com#638).
**Kural:** İş her dilde baştan sona yapılır: örnek veri, ayar, her sayfa, indirilen dosyanın her sayfası, iletiler. Başlığa bakıp "tamam" denmez.
**Koruma:** Ortak ekran testinin `turkce` bölümü (`sablonlar/ekran-testleri/ekran_testleri.py`, sınavı `sablonlar/ekran-testleri/test_turkce.py`); her projenin CI'ında ayarsız koşar. KONTROL_LISTESI madde 34.
**Türdeş:** İngilizcesi olan bütün depolar tarandı; Otopano ve Bütçe Sapma Excel tarafını kendi testleriyle dener.
**Anahtar:** İngilizce, örnek veri, ayar dosyası, uçtan uca, yarı Türkçe, turkce
