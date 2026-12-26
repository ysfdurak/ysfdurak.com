<!-- bolum: Ürün ve iş mantığı -->
### İvme: ödüller tek kayıtta büyüdü, sınıra gelince ödül kararı kaydedilemedi
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-26 · ciddiyet=yuksek · bulan=claude · uygulanir=worker
**Nerede:** ivme-oneri-kaizen › `lib/store.ts` (`ws_doc` → `rewards`)
**Ne oldu:** Ödül sayısı artınca ödül kararı `SQLITE_TOOBIG` ile düştü. Yerelde 8 MB sınırında, yaklaşık 15.700 ödülde görüldü; Cloudflare D1 satır sınırı 2 MB olduğundan orada yaklaşık 3.700 ödül beklenir (bulutta denenmedi). Ekranlar ve yeni öneri çalışmaya devam etti. Gerçek kurumda yaşanmadı.
**Kök neden:** 2.0.0’da öneriler satırlara bölünürken ödüller “öneri dışı küçük parça” sayılıp tek JSON dizisi olarak bırakıldı; oysa her tamamlanan öneriyle büyüyen bir liste. Belgelere de “tek kayıt sınırı yok” yazıldı.
**Nasıl yakalandı:** Kullanıcı 10.000 önerinin düşük olduğunu söyleyince 100.000 öneri ve bağlı ödülleriyle yerel kurum kurulumu denendi.
**Düzeltme:** ivme-oneri-kaizen#131: ödül başına bir satır (`ws_reward`); eski dizi ilk okumada veritabanının içinde bölünür. 15.725 ödüllü eski veri eksiksiz taşındı.
**Kural:** Kullanıldıkça büyüyen liste tek kayıtta tutulmaz; “küçük parça” denen her alan için üst sınır yazılır. Kapasite sözü ana tabloyla değil bağlı kayıtlarla birlikte ölçülür.
**Koruma:** ivme-oneri-kaizen › `tests/odul-satirlari.integration.cjs` (her PR). ortak: yok: bir JSON alanının büyüyüp büyümediği koddan ayırt edilemiyor; ölçüm betiği `tools/yuk-testi/buyuk-veri/`
**Türdeş:** Sunucu projelerinin tablo tanımlarında JSON alanları arandı. Pusula büyüyen kayıtları satırlarda tutuyor; İvme devir listesi 500 kayıtla sınırlı. Aynı hata bulunmadı.
**Anahtar:** SQLITE_TOOBIG, satır sınırı, D1 2 MB, tek JSON, ödül, rewards, büyüyen liste, ws_reward, büyük veri
