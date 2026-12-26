<!-- bolum: Ürün ve iş mantığı -->
### Bozuk CSV sessizce okundu: sütunlar kaydı, satırlar atlandı
**Etiket:** proje=ortak · tarih=2026-12-27 · ciddiyet=yuksek · bulan=ajan · uygulanir=hepsi
**Nerede:** ShiftFlow (CSV okuma), Otopano (tarayıcı motoru), Arıza Defteri (geçmiş kayıt içe aktarma)
**Ne oldu:** Üç projede üç bulgu. ShiftFlow ve Otopano'da bazı satırlar başlıktan fazla alan taşıyınca sütunlar uyarısız kaydı; Otopano'da ülke sayısı 21 yerine 40 çıktı. Arıza Defteri'nde kapanmamış tırnak yüzünden 1.001 satır sessizce atlandı, kalan 1.999 satır yazıldı.
**Kök neden:** Ayrıştırıcı her satırı başlığın alan sayısıyla karşılaştırmadı; fazla alanı attı ya da kaydırdı. Kapanmamış tırnak dosya sonuna kadar tek hücre sayıldı. İçe aktarma özeti okunan ile dosyadaki satır sayısını karşılaştırmadı.
**Nasıl yakalandı:** 27 Aralık 2026 zor veri turu: her bulguyu bir test ajanı buldu, ayrı bir denetim ajanı taze klonda yeniden üretti (74 doğrulanmış bulgu). Girdi: alan sayısı fazla, eksik ve tırnağı kapanmamış dosyalar.
**Düzeltme:** proje düzeltmeleri ayrı PR'larda, 27 Aralık 2026 zor veri turu.
**Kural:** Alan sayısı başlıkla tutmayan satır kaydırılmaz: sayı ve ilk örnek satır numarasıyla uyarı çıkar. Kapanmamış tırnak satır numarasıyla bildirilir. Okunan + atlanan = dosyadaki veri satırı; atlanan 0 değilse nedeni yazar. Tam metin: `docs/KONTROL_LISTESI.md` → "Kural: zor veri" K4.
**Koruma:** ortak: yok: ayrıştırıcının satırı sessizce kaydırdığı koddan görülmez, bozuk dosyayla ortaya çıkar. Yerine ortak girdi takımı: `sablonlar/zor-veri/` (`alan-fazla.csv`, `alan-eksik.csv`, `kapanmamis-tirnak.csv`, beklenenler `beklenen.json`); her proje kendi testine kopyalar.
**Türdeş:** CSV okuyan öteki projeler (Kıyas, Sırdaş, Nabız, İvme, Destek Merkezi, Termin Olasılığı, Teşvik Laboratuvarı) bu üç dosyayla henüz denenmedi; proje PR'larında denenecek. Ortak `sablonlar/ice-aktarma` paketinin bu üç dosyadaki davranışı da ayrıca sınanmalı.
**Anahtar:** CSV, alan sayısı, sütun kayması, kapanmamış tırnak, atlanan satır, içe aktarma özeti, bozuk dosya
