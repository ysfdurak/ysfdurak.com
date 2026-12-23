<!-- bolum: Ürün ve iş mantığı -->
### Dinleme sorusu ses çalmadan soruluyordu
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** İngilizce Atölyesi ünite sonu testi (`unLQ`)
**Ne oldu:** Test, günler önce dinlenmiş metin hakkında soru soruyordu; ölçülen dinleme değil bellekti.
**Kök neden:** Test motorunda ses çalan soru türü yalnız tek cümle içindi; uzun metin için soru metni tek başına kullanıldı.
**Nasıl yakalandı:** Öğretmen gözüyle incelemede.
**Düzeltme:** Metin testin içinde çalar, şıklar dinlemeye başlayınca açılır; ses gelmezse soru puandan düşmeden geçilir.
**Kural:** Bir beceriyi ölçen soru, o beceriyi soru anında kullandırır.
**Koruma:** `tests/uretim_test.py` her ünitede sesli soru olduğunu ve sessiz cihaz yolunu dener.
**Türdeş:** Dinleme yalnız bu projede var.
**Anahtar:** dinleme, test, ölçme, ses
