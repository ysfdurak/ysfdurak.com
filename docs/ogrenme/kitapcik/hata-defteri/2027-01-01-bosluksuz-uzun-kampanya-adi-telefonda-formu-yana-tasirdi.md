<!-- bolum: Arayüz -->
### Boşluksuz uzun kampanya adı telefonda formu yana taşırdı
**Etiket:** proje=ivme-oneri-kaizen · tarih=2027-01-01 · ciddiyet=orta · bulan=ci-test · uygulanir=vps,worker
**Nerede:** ivme-oneri-kaizen `app/globals.css` (.campaign-box)
**Ne oldu:** 80 harflik boşluksuz kampanya adı 360 px ekranda Yeni öneri formunu 946 px taşırdı; ana dalda da vardı.
**Kök neden:** Esnek kutunun içindeki blok `min-width: 0` taşımıyordu. Ortak ekran testi bunu yalnız uzun ad otomatik kaydedildikten sonra gördüğü için bazen kırmızıydı.
**Nasıl yakalandı:** Ara sıra kırmızı olan ekran testinin bulgusu elle üretilince.
**Düzeltme:** ivme-oneri-kaizen#159: `min-width: 0` ve `overflow-wrap: anywhere`.
**Kural:** Kullanıcı metni gösteren esnek kutu `min-width: 0` taşır. Ara sıra kırmızı olan ekran testi yük sayılmadan önce bulgusu elle üretilir.
**Koruma:** `ivme-oneri-kaizen/tests/ekran/ekran_testleri.py` düzen bölümü; aynı denemenin ortak hâli `sablonlar/ekran-testleri/test_duzen.py`
**Türdeş:** yok: eksik `min-width: 0` kaynakta aramayla ayırt edilmez; aynı taşmayı her projenin ekran testindeki ortak düzen bölümü dar ekranda arar
**Anahtar:** yatay taşma, 360 px, min-width 0, overflow-wrap, flex, uzun ad
