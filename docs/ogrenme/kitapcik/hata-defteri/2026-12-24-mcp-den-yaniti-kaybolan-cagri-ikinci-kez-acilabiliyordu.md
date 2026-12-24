<!-- bolum: Ürün ve iş mantığı -->
### MCP'den yanıtı kaybolan çağrı ikinci kez açılabiliyordu
**Etiket:** proje=emanet · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** emanet · `emanet/mcp_sunucu.py` `cagri_ac` (24 Aralık 2026)
**Ne oldu:** Web formundaki tekrar koruması (EM-05) MCP aracında yoktu; Claude zaman aşımından sonra aynı çağrıyı yeniden açabilirdi.
**Kök neden:** Koruma web kapısına yazıldı; aynı işi yapan ikinci kapı ayrı iş sayıldı.
**Nasıl yakalandı:** EM-05 düzeltilirken türdeş taramada görüldü.
**Düzeltme:** Aynı kişi, aynı metin, 10 dakika içinde var olan çağrı döner. İsteğe bağlı `idempotency_key` hesaba bağlıdır.
**Kural:** İki kapılı projede yazma korumaları (tekrar, yetki, sınır) iki kapıda da denenir.
**Koruma:** emanet `tests/test_kalan_24.py`
**Türdeş:** ariza-defteri ve nabiz MCP araçları yalnız okur.
**Anahtar:** MCP, çift kayıt, idempotency, zaman aşımı
