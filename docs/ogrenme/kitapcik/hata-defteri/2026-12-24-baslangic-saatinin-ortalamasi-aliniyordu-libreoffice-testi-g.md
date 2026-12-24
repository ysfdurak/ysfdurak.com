<!-- bolum: Ürün ve iş mantığı -->
### Başlangıç saatinin ortalaması alınıyordu, LibreOffice testi görmedi (tekrar)
**Etiket:** proje=otopano · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Otopano Excel eklentisi 1.2.0 adayı, süreli örnek dosya; kullanıcının bilgisayarındaki gerçek Excel (PR #30)
**Ne oldu:** Yönetici özetinde "Başlangıç saati (ortalama) 0,56, +%16,1" kartı çıktı. "Yılbaşından beri" kartı, verisi 1 Eylül'de başlayan dosyada "Ağustos – Ekim" yazdı.
**Kök neden:** Excel "19:15" yazısını düz sayfaya yazarken sayıya (0,80) çevirir ve saat biçimli hücreyi `Range.Value`'da sayı verir; LibreOffice metin ya da tarih verir. Sütun türü yalnız değere bakıyordu, hücre biçimine bakmıyordu. Ay adı ise ilk haftanın pazartesisinden (31 Ağustos) alınıyordu, verinin ilk gününden değil.
**Nasıl yakalandı:** Yayından önce eklenti gerçek Excel'e kurulup dört örnek dosyayla denendi. CI'daki LibreOffice testleri yeşildi.
**Düzeltme:** #30: günün saati ayrı bir tür (`K_CLOCK`), ne ölçü ne kırılım olur; düz sayfada saat olarak kalır. Ay adı verinin ilk gününden yazılır (eklenti ve web'in Excel çıktısı).
**Kural:** LibreOffice'te sınanan makro, tür farkı olan değerlerde (saat, tarih, sayıya benzeyen metin) Excel'in davranışı taklit edilerek sınanır. Okuma kuralı değişen sürüm yayından önce gerçek Excel'de bir kez kurulup denenir.
**Koruma:** `otopano/excel/test/ar/runduz.py` (Excel'in saat davranışını taklit eder; metin ve hücre biçimli saat dosyaları, düzeltmesiz kodda kırmızı) ve `otopano/html/test/gercek.js`.
**Türdeş:** Web sürümü aynı dosyada saati toplamıyor (denendi). Ay adı hatası web'in Excel çıktısında da vardı, birlikte düzeltildi.
**Anahtar:** Excel, LibreOffice, saat biçimi, 19:15, 0,80, günün saati, ortalama, yılbaşından beri, hafta başı
