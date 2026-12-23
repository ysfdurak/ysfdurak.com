<!-- bolum: Ürün ve iş mantığı -->
### Komut ikinci kez çalışınca müdürlerin açıklamaları siliniyordu
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=masaustu
**Nerede:** `python/butce.py` › `run`, `save_report`
**Ne oldu:** Rapora açıklama yazıldıktan sonra aynı komut "5 rapor kaydedildi" deyip açıklamaları sildi.
**Kök neden:** Dosya yazma, hedefte ne olduğuna bakmadan yenisini koyuyordu. Uygulama her seferinde yeni klasör açtığı için fark edilmemişti.
**Nasıl yakalandı:** Portföy denetiminde açıklama yazılıp komut yinelendi.
**Düzeltme:** Hedefte rapor varsa durur; bilerek yazmak için `--uzerine-yaz` (butce-sapmasi-rapor-otomasyonu PR #72).
**Kural:** İnsanın elle yazdığı dosyanın üzerine sorulmadan yazılmaz.
**Koruma:** Deponun analiz testi komutu iki kez çalıştırır, her PR'da.
**Türdeş:** ShiftFlow'un şablona yazma yolu henüz bu gözle denenmedi.
**Anahtar:** üzerine yazma, açıklama, komut satırı
