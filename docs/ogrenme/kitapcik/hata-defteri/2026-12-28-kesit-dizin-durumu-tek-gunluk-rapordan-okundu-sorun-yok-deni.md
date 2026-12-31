<!-- bolum: Claude'un çalışma ortamı -->
### Kesit dizin durumu tek günlük rapordan okundu, sorun yok denildi
**Etiket:** proje=ysfdurak.com · tarih=2026-12-28 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** Search Console → Sayfa dizine ekleme raporu; `docs/kararlar.md` 26 Aralık bölümü
**Ne oldu:** 26 Aralık'ta "Kesit'te 752 sayfadan 21'i dizin dışı (%3), işlem gerekmez" kararı yazıldı. 28 Aralık'ta aynı rapor 355 Kesit adresini "Keşfedildi - şu anda dizine eklenmiş değil", 24'ünü "Tarandı - şu anda dizine eklenmiş değil" gösterdi: 752 adresin yaklaşık yarısı.
**Kök neden:** Rapordaki sayı dalgalanıyor: "Keşfedildi" grafiği Aralık ortasında 300'ün üstündeydi, birkaç gün 40 dolayına indi, sonra 393'e çıktı. Sayı o düşük günlerde okundu; aynı sayfadaki grafiğe bakılmadı ve listede olmayan adres "dizinde" sayıldı. Oysa Google'ın hiç bilmediği adres hiçbir listede görünmez.
**Nasıl yakalandı:** Kullanıcı durumun yeniden incelenmesini isteyince iki liste satır satır alan adına göre sayıldı.
**Düzeltme:** Karar kaydındaki cümle düzeltildi, kullanıcıya söylendi.
**Kural:** Dizin durumu tek günün sayısından yazılmaz: satırın grafiğine bakılır ve listede olmayan birkaç adres URL denetiminden geçirilir. "Dizin dışı listesinde yok" ile "dizinde" aynı şey değildir.
**Koruma:** `CLAUDE.md` → "Claude'un çalışma ortamı" maddesi (her oturumda yüklenir). Otomatik denetim yok: rapor yalnız oturum açılmış Search Console ekranında, depodan okunamıyor.
**Türdeş:** İngilizce Atölyesi ve ysfdurak.com sayıları da aynı rapordan; 28 Aralık'ta yeniden sayıldı (Türkçe rehber 22, değişmedi).
**Anahtar:** Search Console, dizin, Kesit, Keşfedildi dizine eklenmedi, tek günlük sayı, dalgalanma
