<!-- bolum: Ürün ve iş mantığı -->
### Tek rapora bakan "bozulan bir şey yok" yazısı silme onayı gibi okunuyordu
**Etiket:** proje=measure-sieve · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, `web/js/app.js` (`selectProject`, `renderPanel`), `mcp/server.mjs` (`silme_plani`) (24 Aralık 2026)
**Ne oldu:** Modele bağlı tek rapor yüklenince bütün adaylar baştan seçili geliyor, yeşil kutuda "Yüklenen dosyalarda bozulan bir şey yok" yazıyordu. "Başka rapor varsa sonuç değişir" notu ayrı ve griydi. Başka bir raporun kullandığı ölçü bu onayla silinebilirdi.
**Kök neden:** Cümle yüklenen dosya için doğruydu ama kapsamı göz önünde değildi. Araç, bilmediği bir şeyi (başka rapor var mı) kullanıcıya sormak yerine yok sayıyordu.
**Nasıl yakalandı:** Alan uzmanı gözüyle inceleme: kurumda bir modele birkaç rapor bağlanır.
**Düzeltme:** İkiden az rapor yüklüyken sarı kutuda soru çıkar: "Bu modele bağlı başka rapor var mı? Rapor ekle / Yok, bu kadar". Cevaba kadar aday seçilmez, yeşil cümle yazılmaz. MCP silme planı aynı uyarıyı yazar.
**Kural:** Geri dönüşü zor bir işin onayı, aracın görmediği bilgiye bağlıysa o bilgi önce sorulur. Kapsamı dar "sorun yok" cümlesi yeşil kutuda tek başına durmaz.
**Koruma:** `tests/ekran/temizlik_testi.py` (CI'da)
**Türdeş:** MCP'nin silme planına bakıldı, aynı eksik vardı ve düzeltildi. Örnek modelde soru bilerek sorulmaz. Sorgu Haritası aynı karar motorunu kullanır ama silme listesi üretmediği için ekranına bakılmadı.
**Anahtar:** tek rapor, yanlış güven, silme onayı, yeşil kutu, kapsam
