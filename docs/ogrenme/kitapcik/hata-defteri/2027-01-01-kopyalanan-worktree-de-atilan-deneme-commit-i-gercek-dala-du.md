<!-- bolum: Claude'un çalışma ortamı -->
### Kopyalanan worktree'de atılan deneme commit'i gerçek dala düştü
**Etiket:** proje=claude-ortami · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** `git worktree` ile açılmış çalışma klasörleri
**Ne oldu:** Bozma testi için worktree klasörü `cp -r` ile kopyalandı ve kopyada "deneme" commit'i atıldı. Commit, Emanet ve Destek Merkezi'nin gerçek sürüm dallarına yazıldı. Gönderilmeden görüldü.
**Kök neden:** Worktree'de `.git` klasör değil, asıl deponun yolunu yazan bir dosyadır. Kopya da aynı dalı ve aynı dizini kullanır.
**Nasıl yakalandı:** Göndermeden önce dalın ucuna bakılınca.
**Düzeltme:** İki dal önceki ucuna alındı, değişiklik doğru commit'le yeniden atıldı.
**Kural:** Worktree klasörü kopyalanmaz; deneme klasörü `git clone` ile açılır. Göndermeden önce dalın son commit'leri okunur.
**Koruma:** otomatik koruma yok: commit, depodaki araçlar çalışmadan önce atıldı. Geçici depoda denenen çözüm, ortak deponun pre-commit kancasında `gitdir` yolunu bulunulan klasörle karşılaştırmaktır; kanca depoya commit'lenmediği için her makinede ayrıca kurulur
**Türdeş:** yok: yalnız Claude'un çalışma düzeniyle ilgili, proje kodu yok
**Anahtar:** git worktree, cp -r, kopya klasör, deneme commit, pre-commit, yanlış dal
