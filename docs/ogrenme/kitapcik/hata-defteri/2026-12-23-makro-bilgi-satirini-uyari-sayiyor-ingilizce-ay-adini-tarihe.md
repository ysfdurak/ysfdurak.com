<!-- bolum: Belge ve içerik doğruluğu -->
### Makro bilgi satırını uyarı sayıyor, İngilizce ay adını tarihe çeviriyordu
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Bütçe Sapma makrosu 5.10.5, `MakroAnaliz` ve `MakroOrtak` (23 Aralık 2026)
**Ne oldu:** Makro özeti uyarı sayısını Python raporundan farklı veriyordu, çünkü bilgi satırlarını da sayıyordu. İngilizce raporda "January 2026" yazılan hücre tarihe dönüyordu.
**Kök neden:** Uyarı sayımı satır türüne bakmıyordu. VBA'da `.Value2` ile yazılan ve İngilizce ay adına benzeyen metni Excel tarihe çevirir; Türkçe ay adında çevirmediği için Türkçe rapor sağlamdı.
**Nasıl yakalandı:** Makronun ürettiği özet gerçek Excel'de iki dilde Python özetiyle hücre hücre karşılaştırılınca (229 hücre).
**Düzeltme:** `UyariMi` tek yerde karar veriyor; ay adları metin biçimli hücreye yazılıyor (Bütçe #68, makro 5.10.6). Karşılaştırmada fark 0.
**Kural:** Aynı göstergeyi üreten iki yol hücre hücre karşılaştırılır. VBA'da tarihe benzeyebilecek metin yazılmadan önce hücre metin biçimine alınır.
**Koruma:** `butce-sapmasi-rapor-otomasyonu/tools/vba_araclari.py kontrol` › `parity_checks`; CI'daki "VBA kaynak denetimi" işinde koşar.
**Türdeş:** Otopano'nun VBA eklentisi İngilizcede gerçek Excel'de denendi, ay adları doğru.
**Anahtar:** VBA, Value2, January, tarihe dönüşme, uyarı sayısı, parite
