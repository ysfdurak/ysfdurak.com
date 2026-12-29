<!-- bolum: Sunucu, yük ve yayın -->
### Şablonda düzeltilen CSV hatası sekiz projede kaldı
**Etiket:** proje=ivme-oneri-kaizen,emanet,destek-merkezi,kalkan,aday_atolyesi,termin-olasiligi,kesit-excel,warehouse-decision-lab,otopano · tarih=2026-12-29 · ciddiyet=yuksek · bulan=kullanici · uygulanir=hepsi
**Nerede:** `sablonlar/ice-aktarma` 2.4.0 (27 Aralık 2026); sekiz projede kopya 1.1.0'da, Otopano'da 2.1.0'da
**Ne oldu:** Ortak CSV okuyucusunun "bozuk dosya sessizce okunuyor" düzeltmesi şablonda çıktı ama sekiz projeye gitmedi. İvme'de kapanmamış bir tırnak üç satırı uyarısız tek satıra indiriyordu. Emanet'te "tam liste" seçiliyken yutulan satırların cihazları listede yok sayılıp hurdaya ayrılıyordu. Haftalık tarama kopyaların eski olduğunu 28 Aralık'ta yazdı, kimse ilgilenmedi; kullanıcı "tarama ne buldu, çözüldü mü" diye sorunca görüldü.
**Kök neden:** Şablondan projeye yayma elle ve proje proje yapılıyordu, yarıda kaldığını gösteren bir şey yoktu. Tarama ürün kodundaki eski kopyayı, 30 depodaki test kopyasıyla aynı düzeyde ve aynı cümleyle yazdı; önemli satırlar listede kayboldu. PR denetimi eski bulguyu "tabanda var" diye geçiriyordu, yani kopya sonsuza kadar eski kalabilirdi.
**Nasıl yakalandı:** Kullanıcının sorusu üzerine tarama güncel depolarda yeniden koşuldu ve iki sürüm aynı bozuk dosyayla karşılaştırıldı.
**Düzeltme:** Dokuz projede kopya 2.4.0 oldu, çağıran kod uyarıları gösteriyor. Emanet ve Warehouse Decision Lab'da listede olmayan kayıt ancak tek tek gösterilip onaylanınca kapanıyor.
**Kural:** Şablon düzeltmesi, bütün kopyalar güncellenince biter. Kopyalar tek komutla yayılır; davranış değiştiyse çağıran kod aynı işte uyarlanır. Tarama raporu önce ürün kodundaki sorunu yazar.
**Koruma:** `araclar/portfoy/kopya_yay.py` bütün kopyaları bulur ve yazar. ortak: `araclar/guvenlik/tara.py` `kopya-gecikti`: bir haftadan eski kopya ürün kodunda YÜKSEK olur ve `pr_tara.py` ile projenin sonraki PR'ını durdurur, tabanda olsa da; rapor "Önce bunlar" ile başlar (`araclar/portfoy/test_kopya_yay.py`). Projelerde: `emanet/tests/test_envanter_kapisi.py` ve öteki depoların içe aktarma testleri.
**Türdeş:** Bütün şablon kopyaları tarandı: ekran testi 30 depoda, yük testinin rol denetimi Nabız'da eskiydi; aynı komutla güncellendi.
**Anahtar:** şablon, kopya, yayma, kopya-sapma, kopya-gecikti, ice-aktarma, CSV, tırnak, tam liste, hurdaya ayırma, haftalık tarama
