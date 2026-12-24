<!-- bolum: Sunucu, yük ve yayın -->
### Sürüm açıldı ama paketi üretilmedi
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=masaustu
**Nerede:** `.github/workflows/windows.yml`, v2.7.5
**Ne oldu:** Kullanıcı v2.7.5'i GitHub'da yayımladı; Release'te hiç dosya yoktu. Windows paketini indirmek isteyen eskisini bulurdu.
**Kök neden:** 22 Aralık'ta çift koşuyu önlemek için push'a `branches: [main]` yazıldı. Yayın adımı `refs/tags/v` koşuluyla duruyordu ama iş akışı artık etikette hiç başlamıyordu. Taramanın önerdiği düzeltme metni de etiketi anmıyordu.
**Nasıl yakalandı:** "Yayınladım" denince Release'in dosya listesine bakıldı.
**Düzeltme:** v2.7.5 paketi iş akışı elle çalıştırılıp Release'e eklendi; tetiğe `tags: ['v*']` geri kondu (video-zaman-etudu #76). Taramanın öneri metni düzeltildi.
**Kural:** Tetik daraltılırken aynı dosyadaki koşullu adımların hangi olayla çalıştığına bakılır. Sürüm, Release'te dosyası görülmeden "yayımlandı" sayılmaz.
**Koruma:** `araclar/guvenlik/tara.py` › `actions-olu-etiket` (haftalık, bütün depolar) ve `araclar/guvenlik/test_tara.py`.
**Türdeş:** Klonlanan öteki depolarda arandı, başka yok.
**Anahtar:** release, etiket, tags, paket, Windows, push, branches
