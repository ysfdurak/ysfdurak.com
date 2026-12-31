<!-- bolum: Claude'un çalışma ortamı -->
### Zincirdeki alt PR önce birleşti, yarım sürüm paketlenmeye başladı
**Etiket:** proje=kiyas · tarih=2026-12-28 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** kiyas #56 ve #57; komut zinciri `;` ile yazılmıştı
**Ne oldu:** #57, #56'nın dalına açıktı ve bir kontrolü bitmemişti. Birleştirme durdu ama sonraki komut koştu, #56 düzeltmesiz ana dala girdi ve sürüm koşusu başladı. Koşu 20 saniye içinde iptal edildi; Release çıkmadı. Site yaklaşık on dakika ara hâlle kaldı.
**Kök neden:** Komutlar birbirinin sonucuna bağlanmamıştı; birleştirme betiği dala açık başka PR'a bakmıyordu.
**Nasıl yakalandı:** Birleştirme çıktısı okunurken.
**Düzeltme:** #57 ana dala alındı, 0.7.0 denetlenen kodla yayımlandı. `pr.sh birlestir` artık dalına açık PR varken durur.
**Kural:** Üst üste açılmış PR'lar yukarıdan aşağı birleştirilir; sıralı işte her adım öncekinin başarısına bağlanır.
**Koruma:** `araclar/claude/test_pr.sh` "dala açık başka PR var (zincir)" (CI).
**Türdeş:** yok: bütün depolar aynı `pr.sh`'yi kullanır.
**Anahtar:** zincir PR, stacked, birleştirme sırası, sürüm koşusu, pr.sh
