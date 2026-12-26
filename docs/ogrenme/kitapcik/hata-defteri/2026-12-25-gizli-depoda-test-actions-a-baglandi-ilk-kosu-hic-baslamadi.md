<!-- bolum: Sunucu, yük ve yayın -->
### Gizli depoda test Actions’a bağlandı, ilk koşu hiç başlamadı (tekrar)
**Etiket:** proje=ortak · tarih=2026-12-25 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** Gizli `ysfdurak/sql-atolyesi` · `.github/workflows/kontroller.yml` (25 Aralık 2026)
**Ne oldu:** Yeni gizli deponun testleri her değişiklikte koşacak diye kuruldu ve kullanıcıya öyle söylendi. İlk koşu adım çalıştırmadan düştü: “recent account payments have failed or your spending limit needs to be increased”.
**Kök neden:** Gizli depoda Actions dakikasının ödeme sınırına takıldığı 24 Aralık’ta deftere yazılmıştı; iş akışı kurulurken defterde “gizli depo” diye aranmadı.
**Nasıl yakalandı:** Gönderimden sonra ilk koşunun sonucu beklendi ve iş açıklaması okundu.
**Düzeltme:** Zorunlu test Cloudflare derleme komutuna taşındı (`npm test`): test düşerse yayın olmaz. Actions işi yalnız elle başlatılıyor, Dependabot aylık.
**Kural:** Gizli depoda zorunlu test Actions’a bırakılmaz; yayını yapan yerin derleme komutunda koşar. “Kendiliğinden denenecek” sözü ilk yeşil koşudan sonra verilir.
**Koruma:** sql-atolyesi `package.json` › `npm test` (Cloudflare derleme komutu; kullanıcı bağlantıyı kurunca etkin olur). Tarayıcı isteyen çevrimdışı test burada koşamaz, elle.
**Türdeş:** Öteki gizli depolar: unite-atolyesi (Denetim ve Durum belgesi 25 Aralık’ta aynı biçimde düşüyor, önceki kayıtta açık), sorter-studio ve istatistik (arşivi sunucuya taşındı).
**Anahtar:** GitHub Actions, gizli depo, harcama sınırı, Cloudflare derleme, npm test, tekrar
