<!-- bolum: Ürün ve iş mantığı -->
### Soru denetimi bankaların yarısını hiç ölçmedi, birini de yanlış dosyadan ölçtü
**Etiket:** proje=ingilizce-ogrenme-atolyesi, unite-atolyesi · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** İngilizce Atölyesi `tests/soru-denetimi.cjs`, Ünite Atölyesi `testler/soru_denetimi.cjs` (23 Aralık 2026)
**Ne oldu:** İngilizce'de denetim yalnız sınav bankasının ana sorularına bakıyordu. Okuma, konuşma, hikâye, durum görevi, deneme okuması ve iş soruları (3.276 soru) ölçülmedi; doğru şık bunların %52–75'inde en uzundu. Ünite'de ham dosya ölçüldü, kullanıcıya %43 denildi; yayındaki kitap %30'du.
**Kök neden:** "Bu depoda kaç soru var, kaçını ölçtüm?" sorusu sorulmadı. Denetim bulduğu soruyu saydı, bulmadığını söylemedi; dosyanın öğrenciye giden dosya olup olmadığına da bakılmadı.
**Nasıl yakalandı:** Kullanıcı "sen ele al düzelt" deyince bankalar dosya dosya tarandı.
**Düzeltme:** 1.700 kadar yanlış şık yeniden yazıldı. İki denetim de yayındaki dosyaları okuyor.
**Kural:** Ölçüm aracı kapsamını da yazar: ölçülen ve ölçülmeyen soru sayısı. Ölçülen dosya, kullanıcının gördüğü dosyadır.
**Koruma:** `ingilizce-ogrenme-atolyesi/tests/soru-denetimi.cjs` `veri/` altında listede olmayan soru bankası bulursa, `unite-atolyesi/testler/soru_denetimi.cjs` listede olmayan kitap bulursa kırmızı olur.
**Türdeş:** Bütün depolar aynı soru biçimiyle tarandı. Kesit Power BI, SQL, Python, Excel ve İstatistik'te ölçülen sayı içerikle uyuşuyor.
**Anahtar:** kapsam, ölçülmeyen banka, soru bankası, ham dosya, yayındaki dosya
