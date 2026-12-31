<!-- bolum: Arayüz -->
### SSMS panelinde sekmeler yer değiştiriyor, harita okunmayacak kadar küçülüyordu
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-31 · ciddiyet=dusuk · bulan=claude · uygulanir=masaustu
**Nerede:** sorgu-haritasi `ssms-eklenti/panel/` (SSMS içindeki panel).
**Ne oldu:** Gerçek SSMS 18'de panel yaklaşık 230 piksel genişlikte açıldı. Harita sekmesine geçince üstte ifade listesi belirdi, sekmeler aşağı kaydı ve sonraki tıklama listeye gitti. Harita bu genişliğe sığdırıldığı için yazılar okunmuyordu. Parametre ve işlevden gelen sütunlara "sabit değer" deniyordu.
**Kök neden:** Panel 420 pikselde tasarlanıp denendi; 260 pikselde yalnız taşmaya bakıldı, okunurluğa ve sekmelerin yerine bakılmadı.
**Nasıl yakalandı:** Panel birleştirilmeden önce kullanıcının SSMS'inde 154 satırlık bir yordamla denendi.
**Düzeltme:** sorgu-haritasi#95: ifade listesi sekmelerin altında, harita en az %85 boyda açılıyor (kaydırılır, Sığdır hepsini gösterir), açıklama "sabit, parametre ya da işlev".
**Kural:** Başka programın içine giren panel, o programın verdiği varsayılan genişlikte denenir. Dar ekran testi taşmanın yanında yazı boyuna ve düğmelerin yerinde kaldığına da bakar.
**Koruma:** sorgu-haritasi `tests/ekran/panel_testi.py` PNL-10 (CI): 230 pikselde sekmenin yeri, haritanın boyu ve parametre açıklaması.
**Türdeş:** `git grep -E "ToolWindowPane|createWebviewPanel|registerWebviewViewProvider"`: destek-merkezi@ceb8222382: 0 dosya eşleşti · durus-ergonomi@f5f832ccf2: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@d24af936c0: 0 dosya eşleşti · ShiftFlow@f9078bf968: 0 dosya eşleşti · otopano@f80ecbd63d: 0 dosya eşleşti; başka programın içinde duran panel yalnız sorgu-haritasi'nda var. VS Code eklentisi panel açmaz, bulguyu satırın üstünde gösterir.
**Anahtar:** SSMS, dar panel, sekme kayması, harita ölçeği, sabit değer
