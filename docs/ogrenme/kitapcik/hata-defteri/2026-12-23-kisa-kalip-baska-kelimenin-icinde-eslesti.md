<!-- bolum: Ürün ve iş mantığı -->
### Kısa kalıp başka kelimenin içinde eşleşti
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** İngilizce Atölyesi rol oyunu (`tools/icerik/is_icerik.py`)
**Ne oldu:** Kabul kalıbı `me`, "some" ve "time" içinde de geçtiği için alakasız cevap doğru sayılıyordu; "yes" tek başına üç adımı geçiyordu.
**Kök neden:** Kalıplarda kelime sınırı yoktu ve yalnız örnek cevabın geçtiği denetleniyordu; yanlış cevabın geçmediği denetlenmiyordu.
**Nasıl yakalandı:** Kod okunurken kalıplar tek tek okununca.
**Düzeltme:** Kalıplar kelime sınırıyla yazıldı, tek kelimelik cevap reddedilir.
**Kural:** Serbest cevabı kalıpla denetleyen her yerde iki liste denenir: geçmesi gerekenler ve geçmemesi gerekenler.
**Koruma:** `is_icerik.py` alakasız dört cümleyi her adımda dener; `tests/uretim_test.py` farklı doğru cevapları dener.
**Türdeş:** Kalıpla cevap denetleyen Aday Atölyesi ve Diyalog Atölyesi'nde aranmadı, bakılacak.
**Anahtar:** regex, kelime sınırı, kalıp, serbest cevap
