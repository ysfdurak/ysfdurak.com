<!-- bolum: Sunucu, yük ve yayın -->
### Alınamayan uygulama yedeği telefona bildirilmiyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=vps
**Nerede:** `sunucu/yedek.sh`, `sunucu/nobetci.sh` › `yedek_denetle`
**Ne oldu:** Arıza Defteri'nin ya da Pusula'nın gece yedeği alınamasa da haber gelmiyordu; nöbetçi yalnız PostgreSQL dökümünün yaşına bakıyordu. PostgreSQL dökümü hata verirse uygulama yedekleri hiç denenmiyordu.
**Kök neden:** Yedek betiği hatayı günlüğe yazıp geçiyordu. İlk hata bütün betiği durduruyordu. Nöbetçi uygulama listesini bilmiyordu.
**Nasıl yakalandı:** Portföy denetiminde her uygulamanın yedeği tek tek bozulup nöbetçinin ne dediğine bakıldı.
**Düzeltme:** Yedek her uygulamanın sonucunu `son-durum.tsv`'ye yazar, biri hata verse de ötekiler sürer. Nöbetçi hatayı uygulama adı ve nedeniyle her yedek turunda bir kez bildirir. 7 günlük temizlik her uygulamanın en yeni yedeğini korur.
**Kural:** Çok parçalı iş, sonucunu parça parça yazar; izleyen en iyi parçaya değil her parçaya bakar.
**Koruma:** `sunucu/test/yedek-sqlite.test.sh` ve `sunucu/test/nobetci-yedek.test.sh`, her PR'da.
**Türdeş:** Aylık geri yükleme provası PostgreSQL'i kapsıyor; SQLite uygulamalarının geri açılması denetim raporunun D paketinde.
**Anahtar:** yedek, nöbetçi, ntfy, SQLite, sessiz hata
