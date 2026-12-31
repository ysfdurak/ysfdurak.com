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
**Türdeş:** Başka programın içinde açılan öteki yüz VS Code paneli (sorgu-haritasi `vscode/`): haritayı editör alanında tam genişlikte açar, dar panel değil. Measure Sieve düğmesi ayrı pencerede açılır.
**Anahtar:** SSMS, dar panel, sekme kayması, harita ölçeği, sabit değer
