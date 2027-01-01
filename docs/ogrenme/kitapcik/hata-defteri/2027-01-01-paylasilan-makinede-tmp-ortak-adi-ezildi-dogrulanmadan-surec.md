<!-- bolum: Claude'un çalışma ortamı -->
### Paylaşılan makinede /tmp ortak adı ezildi, doğrulanmadan süreç kapatıldı
**Etiket:** proje=claude-ortami · tarih=2027-01-01 · ciddiyet=orta · bulan=ajan · uygulanir=claude-ortami
**Nerede:** Aynı makinede yan yana çalışan alt ajanlar; `/tmp` altındaki deneme dosyaları ve sunucular
**Ne oldu:** Yan yana çalışan ajanlar `/tmp` altında aynı ortak adı kullandı. Bir süreç de kimin başlattığı doğrulanmadan kapatıldı.
**Kök neden:** 15 Aralık'taki kural yalnız oturum klasörünü anlatıyordu, `/tmp` ve süreçler yazılmamıştı.
**Nasıl yakalandı:** Turu yürüten oturum raporları karşılaştırırken.
**Düzeltme:** kural bu kayıtla genişletildi: geçici dosya adı görev adıyla başlar, her ajan kendi port aralığını kullanır.
**Kural:** Geçici dosya adı görev adıyla başlar. Yalnız kendi başlattığın süreç, kaydettiğin numarayla kapatılır; `pkill` ve "portu tutanı kapat" kullanılmaz. Numara kayıtlı değilse `/proc/<no>/cwd` ile kimin olduğuna bakılır, emin olunmuyorsa başka port seçilir.
**Koruma:** otomatikleşmiyor: makine paylaşımı araç düzeyinde; ajan istemine port aralığı ve dosya adı öneki yazılır, alt ajan klasör kuralı `araclar/inceleme/README.md` dosyasında
**Türdeş:** yok: yalnız Claude'un çalışma düzeniyle ilgili, proje kodu yok
**Anahtar:** /tmp, ortak ad, pkill, süreç kapatma, port, paralel ajan, paylaşılan makine
