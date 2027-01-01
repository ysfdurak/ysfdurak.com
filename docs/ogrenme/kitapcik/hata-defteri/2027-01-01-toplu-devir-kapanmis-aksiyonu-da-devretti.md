<!-- bolum: Ürün ve iş mantığı -->
### Toplu devir kapanmış aksiyonu da devretti
**Etiket:** proje=ivme-oneri-kaizen · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ivme-oneri-kaizen `lib/workflow.ts` (reassignUser)
**Ne oldu:** Ekran 0 açık aksiyon derken devir 1 aksiyon devretti; kapanmış işin sorumlusu değişti.
**Kök neden:** Kapalı durum listesi elle yazılmıştı, "Yapılamadı" eksikti.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ivme-oneri-kaizen#160: liste tamamlandı.
**Kural:** Kapalı durum listesi yeni durum eklenince bütün kopyalarında aranır; işlem sonucu ekrandaki sayıyla karşılaştırılır.
**Koruma:** `ivme-oneri-kaizen/tests/siradaki-ocak.test.ts` (CI: scripts/test.sh).
**Türdeş:** yok: kapalı durumların adı her projede ayrı; listeyi iki yerde elle tutan aksiyon devri yalnız İvme'de
**Anahtar:** Yapılamadı, devir, kapalı durum listesi, workloadOf
