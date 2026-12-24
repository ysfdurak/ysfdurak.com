<!-- bolum: Ürün ve iş mantığı -->
### Yeni özellik yalnız tarayıcı sürümüne eklendi, masaüstü geride kaldı (tekrar)
**Etiket:** proje=ShiftFlow, video-zaman-etudu · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=masaustu
**Nerede:** ShiftFlow hazır rapor önerisi (SHI-05, #66); Video İş Etüdü iki gözlemci, gözlem ayrıntısı, aynı kodlu paket sorusu ve çevrim sınırı
**Ne oldu:** "Masaüstü ve tarayıcı her zaman eşit" kararına rağmen ShiftFlow'da iki işlemde rapor yalnız demoya geldi. Video İş Etüdü'nde dört iş yalnız tarayıcıdaydı; aynı kodlu paket Windows'ta sorulmadan ikinci etüt oluyordu.
**Kök neden:** ShiftFlow'da kural ortak motora değil demonun köprüsüne (`web/sfweb.py`) yazıldı. Eşitlik testleri var olan adımları ve hesapları karşılaştırıyor, bir sürüme yeni eklenen ekran işini görmüyordu.
**Nasıl yakalandı:** Yol haritası kontrolünde sürüm notları iki sürüm için yan yana okununca (kullanıcı "eşleşmesi olmayan proje var mı" diye sordu).
**Düzeltme:** ShiftFlow #67 (kural `shiftflow/engine/suggestion.py`'de, iki arayüz onu çağırır); video-zaman-etudu #76 (Windows 2.8.0, hesap `Core/Observers.cs`).
**Kural:** Karar veren kod ortak motorda durur, arayüz yalnız gösterir. Bir sürüme ekran işi eklenen PR ötekine de ekler ya da farkı README'ye yazar.
**Koruma:** `ShiftFlow/tests/test_ui_oneri.py` (iki arayüz aynı dosyada aynı akışı kurar) ve `video-zaman-etudu/Checks/V2Checks.cs` (ortak örnekler); her PR'da. Yeni eklenen ekran işini kendiliğinden yakalayan genel bir denetim yok: iki sürümün menüleri ayrı teknolojide.
**Türdeş:** Duruş'ta masaüstü web dosyasının kopyasıdır, `tools/masaustu-esit.mjs` denetliyor. Otopano'da girintili ad, öğretim yılı, gösterge tablosu ve saat süresi eklentide yok (açık). Bütçe'de Tanımlar ekranının makroda ve Power Query'de olmaması bilinçli karar.
**Anahtar:** sürüm eşitliği, masaüstü, demo, ortak motor, iki gözlemci, hazır rapor
