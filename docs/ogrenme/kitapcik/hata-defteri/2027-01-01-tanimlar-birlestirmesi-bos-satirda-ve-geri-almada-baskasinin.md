<!-- bolum: Ürün ve iş mantığı -->
### Tanımlar birleştirmesi boş satırda, geri almada ve metin listesinde başkasının kaydını sildi
**Etiket:** proje=ivme-oneri-kaizen · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** ivme-oneri-kaizen `lib/pencere.ts` (ucluBirlestir), `app/otomatik-kayit.tsx` (geri al), `app/definitions-page.tsx`, `app/definition-lists.tsx`
**Ne oldu:** Adı yazılmamış satır varken öteki sekmenin departmanı silindi; Geri al başkasının lokasyonunu da kaldırdı; eş anlam satırları birleşmedi.
**Kök neden:** Birleştirme yalnız adı olan satırlarla denenmişti; geri alma eski listenin tamamını yazıyordu; iki liste düz metin tutuluyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ivme-oneri-kaizen#160: adsız satır eşleme dışında yerinde kalır; geri alma yalnız kendi farkını ters çevirir; listeler satır satır tutulur.
**Kural:** Geri al, kaydın tamamını değil kendi değişikliğini ters çevirir. Birleştirme testi yarım yazılmış satırla da koşar.
**Koruma:** `ivme-oneri-kaizen/tests/siradaki-ocak.test.ts`, `ivme-oneri-kaizen/tests/ekran/iki_sekme_testi.py` (CI).
**Türdeş:** yok: listeyi yazarken kendiliğinden kaydedip iki sekmeyi birleştiren ve Geri al sunan ekran yalnız İvme'nin Tanımlar sayfası
**Anahtar:** üç yönlü birleştirme, geri al, boş satır, eş anlam, iki sekme
