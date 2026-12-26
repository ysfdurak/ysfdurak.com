<!-- bolum: Sunucu, yük ve yayın -->
### Bekleyen PR issue'su bitmiş PR'la dört gün açık kaldı: okunamayan gizli depolar kapanmayı hep engelliyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-26 · ciddiyet=dusuk · bulan=claude · uygulanir=claude-ortami
**Nerede:** `scripts/yapilacaklar-esitle.mjs` › "Bekleyen onay bildirimi"; açık depodaki #447 (22–26 Aralık 2026)
**Ne oldu:** "3 günü geçen açık PR'lar" issue'su 22 Aralık'ta bir PR ile açıldı. PR kapandı, eşitleme her koşuda "Bekleyen PR: 0" yazdı ama issue kapanmadı; dört gün boyunca bitmiş bir işi bekliyor gösterdi.
**Kök neden:** Kapanma koşulu "bekleyen yok VE bakılamayan depo yok" idi. Amaç, erişim sorununda yanlışlıkla kapatmamaktı; ama PR'larına hiç bakılamayan üç gizli depo (jetonun PR izni yok) yüzünden "bakılamayan depo yok" hiçbir koşuda doğru olmadı. Kalıcı bir durum geçici hata gibi ele alındı; koşulun hiç sağlanmadığını gösteren bir deneme de yoktu.
**Nasıl yakalandı:** Liste gizli depoya taşınırken açık depoda kalan issue'lara bakıldı; #447'nin son güncellemesi 22 Aralık'tı ve içindeki PR kapalıydı.
**Düzeltme:** Kapanma kararı saf işleve alındı (`bekleyenKapanir`): bekleyen kalmadıysa kapanır; yalnız issue'da PR'ı yazan bir depoya bakılamıyorsa bekler. #447 elle kapatıldı (issue artık gizli depoda tutuluyor).
**Kural:** "Şu olursa yapma" koşulu yazarken o şeyin kalıcı olarak doğru olabileceği durumu sor (hiç okunamayan depo, hiç verilmeyen izin). Koruyucu koşul, koruduğu işi sonsuza dek durduruyorsa koruma değildir. Kendiliğinden kapanan her kayıt için "kapanıyor mu" denemesi yazılır.
**Koruma:** `scripts/yapilacaklar-kural.test.mjs` › "bekleyen PR issue'su: bekleyen kalmayınca kapanır…" (ilgisiz gizli depolar bakılamazken kapanır; PR'ı yazan depoya bakılamıyorsa bekler). ortak: yok: betik yalnız bu depoda.
**Türdeş:** Aynı gün bakıldı. `scripts/portfoy-otomasyon.mjs` aynı koşulu kullanıyor ama yalnız açık depoları okuduğu için kalıcı takılmıyor (son koşu yeşil). `scripts/is-izleme.mjs` issue'yu "sorun listesinde yoksa" kapatıyor, bu kalıp orada yok. Aynı betikte canlı liste issue'su kapanmaz, hep güncellenir.
**Anahtar:** bekleyen-pr, issue kapanmıyor, gizli depo, bakılamayan depo, koruyucu koşul, kalıcı durum
