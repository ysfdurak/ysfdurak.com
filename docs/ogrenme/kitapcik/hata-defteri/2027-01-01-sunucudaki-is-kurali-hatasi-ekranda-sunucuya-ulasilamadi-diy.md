<!-- bolum: Arayüz -->
### Sunucudaki iş kuralı hatası ekranda "Sunucuya ulaşılamadı" diye göründü
**Etiket:** proje=ivme-oneri-kaizen · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ivme-oneri-kaizen `app/api/command/route.ts`, `lib/proposal-import.ts`
**Ne oldu:** Sorumlusu girilmemiş bölüme "Kazanç onayı" satırı aktarılınca sunucu 500 döndü, form bunu bağlantı sorunu sandı.
**Kök neden:** `return importProposals(...)` beklenmeden döndüğü için try/catch hatayı yakalamıyordu; önizleme de eksik sorumluyu söylemiyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ivme-oneri-kaizen#160: `return await`; eksik sorumlu satır numarasıyla önizlemede söylenir.
**Kural:** try içinde dönen async çağrı `return await` ile yazılır. Test, işlevin içinden hata fırlatıp 400 bekler.
**Koruma:** `ivme-oneri-kaizen/tests/round12.integration.cjs`, `ivme-oneri-kaizen/tests/siradaki-ocak.test.ts` (CI: scripts/test.sh).
**Türdeş:** yok: try içinde beklenmeden dönen async çağrı düz aramayla ayırt edilemediği için on sunuculu depo (ysfdurak.com, aday_atolyesi, pusula-is-takip, destek-merkezi, diyalog-atolyesi, termin-olasiligi, nabiz, zimmet, kalkan, ariza-defteri) küçük bir betikle tarandı, üç yer çıktı ve zararsız: Aday'da hazır aracın JSON yazan işlevi, Arıza Defteri'nde hatasını kendi yakalayan pano yenilemesi. Emanet ve Nabız Analiz Python'dur
**Anahtar:** return await, try catch, 500, sunucuya ulaşılamadı, aktarım
