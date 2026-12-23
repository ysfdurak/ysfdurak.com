<!-- bolum: Ürün ve iş mantığı -->
### Yazma çalışmasında başka bir kelime doğru sayılıyordu
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** `app.js` › `judge`
**Ne oldu:** "hafta" için "weak" yazınca "küçük bir yazım farkı" deyip doğru sayıyor, kelimeyi günler sonraya erteliyordu.
**Kök neden:** Yazım hatası yalnız harf farkıyla ölçülüyordu; yazılanın başka bir kelime olup olmadığına bakılmıyordu.
**Nasıl yakalandı:** Portföy denetiminde A1 kelimelerinin bir harf uzağındaki komşuları çıkarıldı.
**Düzeltme:** Yazılan havuzdaki başka bir kelimeyse yanlış sayılır, anlamı gösterilir (ingilizce-ogrenme-atolyesi PR #65).
**Kural:** Hoşgörü yalnız anlamsız yazıma uygulanır; başka bir geçerli cevap hoş görülmez.
**Koruma:** Deponun `cevap-kontrol` testi, her PR'da.
**Türdeş:** Ünite Atölyesi ve Kesit serbest cevapları henüz bakılmadı.
**Anahtar:** yazım hatası, uzaklık, kelime, FSRS
