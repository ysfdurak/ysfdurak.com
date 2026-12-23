<!-- bolum: Ürün ve iş mantığı -->
### Hurdaya ayrılan ekipman bakım aralığını üç katına çıkarıyordu
**Etiket:** proje=nabiz-analiz · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=vps
**Nerede:** `analiz/veri.py` › `donguler`
**Ne oldu:** İki hurda forklift bugüne kadar arızasız çalışmış sayılınca bakım önerisi 52 günden 180 güne çıkıyordu.
**Kök neden:** Son döngü her ekipmanda bugüne kadar uzatılıyordu; ekipmanın hizmetten çıktığına bakılmıyordu.
**Nasıl yakalandı:** Portföy denetiminde cevabı bilinen benzetim verisi kullanıldı.
**Düzeltme:** Pasif ekipmanın son döngüsü pasif gününde ya da son kaydında kesilir (nabiz-analiz PR #28).
**Kural:** Süreye dayalı hesapta her birimin izlem bitişi ayrı tutulur; "kayıt yok" ile "arıza yok" karıştırılmaz.
**Koruma:** `tests/test_veri_ve_kor_tahmin.py`, her PR'da.
**Türdeş:** Arıza Defteri'nin MTBF hesabı denetimde AD-07 olarak ayrıca kayıtlı, henüz düzeltilmedi.
**Anahtar:** Weibull, sansür, pasif ekipman, bakım aralığı
