<!-- bolum: Belge ve içerik doğruluğu -->
### MCP'de `kisi_sayisi` ekip büyüklüğü sanılıyordu
**Etiket:** proje=tesvik-laboratuvari · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** tesvik-laboratuvari, `mcp/server.mjs` (`kurali_dene`) (24 Aralık 2026)
**Ne oldu:** `kisi_sayisi: 1` verilince 20 kişilik örnek ekip hesaplandı, yalnız tablo 1 satır gösterdi ("Kişiler (1/20)"). "5 kişilik ekipte ne olur" sorusunun cevabı yanlış ekipten gelirdi.
**Kök neden:** Parametre adı iç kullanımı (tabloda kaç satır) değil, soruda geçen kavramı (ekip kaç kişi) çağrıştırıyordu. Yapay zekâ aracı ada bakarak doldurur.
**Nasıl yakalandı:** Denetimde MCP aracı ilk kez gelen biri gibi, yalnız adlara bakarak kullanıldı.
**Düzeltme:** Ad `tabloda_goster` oldu; açıklaması ekip büyüklüğü olmadığını ve `ekip.tipler` yolunu söylüyor. Eski ad hata verir ve geçerli alanları yazar.
**Kural:** Yalnız görünümü değiştiren parametrenin adı bunu söyler (tabloda_, listede_). Parametre adı, kullanıcının sorusundaki başka bir kavramla karışıyorsa değiştirilir.
**Koruma:** `tests/mcp.test.mjs` (CI'da `npm test`)
**Türdeş:** Aynı sunucunun öbür altı aracına bakıldı, benzer ad yok. Bu turdaki dört depodan kiyas (`farklari_listele`) ve sorgu-haritasi (`ifade`) adlarına göz atıldı, karışan ad görülmedi; öbür depolara bakılmadı.
**Anahtar:** MCP, parametre adı, ekip büyüklüğü, tablo satırı, yanlış anlaşılan ad
