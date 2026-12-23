<!-- bolum: Arayüz -->
### İngilizce demoda kişi adları Türkçeydi, test bunu serbest sayıyordu
**Etiket:** proje=emanet · tarih=2026-12-23 · ciddiyet=orta · bulan=kullanici · uygulanir=hepsi
**Nerede:** İngilizce sürümü olan demolar; Emanet `web/app.js` ve `tests/test_ingilizce.py`, Diyalog Atölyesi `web/ornek-oturum-en.json`, Zimmet `web/i18n-en.js` (23 Aralık 2026)
**Ne oldu:** İngilizce ekranda "Kaan Aydemir", Diyalog'da "Hülya" yazıyordu. Evrende İngilizce karşılıklar vardı, çoğu proje kullanmıyordu. Adlar çevrilince Emanet'in izin ekranı İngilizcede başka bir kişiyle açıldı (yayına çıkmadan yakalandı).
**Kök neden:** Testler evrendeki bütün kişi adlarını özel ad sayıp izin listesine koyuyordu; Diyalog testi "Serkan" sözcüğünü elle siliyordu. Emanet'te varsayılan kişi kimlikle değil adla seçiliyordu (`p.ad === "Elif Kaya"`).
**Nasıl yakalandı:** Kullanıcı kararıyla başlatılan taramada; varsayılan kişi farkını `ekran_testleri.py` `dil` bölümü iki dilin sayıları tutmayınca buldu.
**Düzeltme:** `sablonlar/evren/adlar-en.mjs` ve `adlar_en.py` (Arıza Defteri #66, Nabız #91, Zimmet #72 ve #73, Emanet #92); Destek #77, Pusula #104, Teşvik #32 ve Diyalog #81 kendi sözlüğüyle. Kurum kurulumunda ad çevrilmez.
**Kural:** İzin listesi bulguyu gizleyebilir: yalnız iki dilde de aynı kalması gereken ad (mağaza, şehir, ürün) yazılır. Kod kişiyi görünen adıyla seçmez.
**Koruma:** `sablonlar/ekran-testleri/ekran_testleri.py` `turkce` bölümü evrendeki Türkçe kişi adını bulgu sayar (`test_turkce.py`); `sablonlar/evren/test_adlar_en.py`; her projede "İngilizce demoda Türkçe kişi adı kalmaz" testi.
**Türdeş:** İngilizce sürümü olan bütün depolar tarandı; ortak test 28 depoda eşitlendi. Kesit, Kalkan, Aday, İngilizce Atölyesi ve Ünite yalnız Türkçe.
**Anahtar:** İngilizce demo, kişi adı, izin listesi, ad_en, evren, adla seçim
