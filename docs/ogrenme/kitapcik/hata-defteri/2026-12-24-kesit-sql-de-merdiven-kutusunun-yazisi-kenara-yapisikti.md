<!-- bolum: Ürün ve iş mantığı -->
### Kesit SQL'de "Merdiven" kutusunun yazısı kenara yapışıktı
**Etiket:** proje=kesit-sql · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-sql `index.html`, `merdivenHTML`, Pratik sayfası (telefon ve bilgisayar) (24 Aralık 2026)
**Ne oldu:** Kutunun iç boşluğu yoktu; başlık ve düğme çerçeveye değiyordu.
**Kök neden:** `.panel` sınıfı yalnız zemin ve çerçeve verir, iç boşluğu her kutu kendi yazar. Bu kutuda unutulmuş.
**Nasıl yakalandı:** Telefon ekranına elle bakınca (Grup A).
**Düzeltme:** Öteki kutularla aynı iç boşluk.
**Kural:** Kutunun yazısı kenardan en az 8 piksel içeride olur; bu gözle değil ölçerek denetlenir.
**Koruma:** kesit-sql `tests/tarayici_on_test.py` 9. adım (390 pikselde 11 ekran; düzeltmeden önce kırmızı görüldü)
**Türdeş:** Aynı ölçüm öteki dört Kesit'te 51 ekranda koşuldu (kutu sınıfları: panel, article, card, callout, kart); kusurlu kutu çıkmadı. İki sonuç gerçek hata değildi: Excel tablosunun hücresi ve dolgulu panelin içindeki açılır başlık.
**Anahtar:** iç boşluk, padding, panel, telefon
