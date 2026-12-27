<!-- bolum: Ürün ve iş mantığı -->
### Sayı, tarih ve anahtar yazımı sessizce tahmin edildi
**Etiket:** proje=ortak · tarih=2026-12-27 · ciddiyet=yuksek · bulan=ajan · uygulanir=hepsi
**Nerede:** Kıyas (anahtar, tarih, sayı), Otopano (eşleşme kontrolü), ShiftFlow (Eşleştir), Teşvik Laboratuvarı (döküm)
**Ne oldu:** Dört projede dokuz bulgu. Kıyas'ta "1E3" ile "1000" aynı anahtar sayıldı; 01.01.26, 1 Ocak 2026, tireli ve kısa ay adlı tarihler tanınmayıp bütün satırlar "değişti" çıktı; "0.685" Türkçe binlik sanılıp toplam 1000 katı oldu. Otopano metin "-123" anahtarını 123 sayısına "güvenli düzeltme" saydı. ShiftFlow'da Eşleştir IST-01 ile ist-01'i eşleştirmedi. Teşvik Laboratuvarı'nda "12,500" 12,5 okundu (toplam binde bire düştü) ve aynı kişi harf farkıyla iki kişi sayıldı.
**Kök neden:** Araç iki türlü okunabilen değeri tek türlü okudu ve bunu söylemedi. Anahtar sütunu sayıya çevrildi. Türkçe küçültme (`toLocaleLowerCase('tr')`) tek başına kullanıldı: I harfi ı oldu, düz yazılmış "ist" ile tutmadı.
**Nasıl yakalandı:** 27 Aralık 2026 zor veri turu: her bulguyu bir test ajanı buldu, ayrı bir denetim ajanı taze klonda yeniden üretti (74 doğrulanmış bulgu).
**Düzeltme:** proje düzeltmeleri ayrı PR'larda, 27 Aralık 2026 zor veri turu.
**Kural:** Anahtar metindir, sayıya çevrilmez. Belirsiz sayı yazımında araç seçimini söyler, kullanıcı değiştirebilir. Desteklenen tarih yazımları belgede listelenir; tanınmayan yazım "değişti" sayılmaz, bildirilir. Harfe duyarsız karşılaştırma I, İ, ı, i için de duyarsızdır. Tam metin: `docs/KONTROL_LISTESI.md` → "Kural: zor veri" K3.
**Koruma:** ortak: yok: yazımın sessizce tahmin edildiği koddan görülmez, yalnız girdiyle ortaya çıkar. Yerine ortak girdi takımı: `sablonlar/zor-veri/` (`anahtarlar.csv`, `sayi-yazimi.csv`, `tarih-yazimlari.csv`, `harf-anahtarlari.csv`, beklenenler `beklenen.json`); her proje kendi testine kopyalar.
**Türdeş:** Dosyadan sayı, tarih ya da anahtar okuyan öteki projeler (Sırdaş, Bütçe Sapma, Termin Olasılığı, Destek Merkezi, İvme içe aktarma) bu takımla henüz denenmedi; proje PR'larında denenecek.
**Anahtar:** 1E3, baştaki sıfır, eksi işareti, binlik, ondalık, 12,500, 0.685, tarih yazımı, Ocak, I İ ı i, toLocaleLowerCase, anahtar sütunu
