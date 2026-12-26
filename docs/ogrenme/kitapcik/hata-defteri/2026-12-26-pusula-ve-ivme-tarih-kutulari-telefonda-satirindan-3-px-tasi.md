<!-- bolum: Arayüz -->
### Pusula ve İvme: tarih kutuları telefonda satırından 3 px taşıyordu
**Etiket:** proje=ivme-oneri-kaizen,pusula-is-takip · tarih=2026-12-26 · ciddiyet=dusuk · bulan=ci-test · uygulanir=hepsi
**Nerede:** pusula-is-takip › `src/styles.css` `.log-list time` (Ayarlar › yetki geçmişi); ivme-oneri-kaizen › `app/globals.css` `.two-col` (Kullanıcılar › "İlk gün / Son gün")
**Ne oldu:** 600 harflik boşluksuz metin yazıldıktan sonra iki ekranda da kutu içeriği telefon genişliğinde 3 px taştı. Veri ve işlem etkilenmedi.
**Kök neden:** Pusula: tarih sütunu `width:92px` ile sabitti ve satır kırılmıyordu; metin sütundan genişti. İvme: `1fr 1fr` ızgarada tarih kutusunun kendi en az genişliği sütunu büyüttü.
**Nasıl yakalandı:** Gece hoyrat testi (Pusula) ve İvme rastgele testinin yerelde aynı tohumla koşulması.
**Düzeltme:** pusula-is-takip#117: `min-width:92px`. ivme-oneri-kaizen#129: `.two-col` çocuklarına ve kutularına `min-width:0; max-width:100%`. İvme Kullanıcılar ekranı aynı tohumla yeniden denendi, bulgu yok.
**Kural:** Kırılmayan metin taşıyan sütuna sabit `width` değil `min-width` verilir; ızgaradaki form kutusu `min-width:0` alır.
**Koruma:** iki deponun `tests/ekran/hoyrat.py` koşusu. ortak: yok: ortak hoyrat testi taşmayı her projede zaten ölçüyor
**Türdeş:** Bulgu bu iki projenin kırmızı koşusundan çıktı; öteki projelerin CSS'inde ayrıca arama yapılmadı.
**Anahtar:** taşma, 3 px, two-col, log-list, tarih kutusu, min-width, hoyrat
