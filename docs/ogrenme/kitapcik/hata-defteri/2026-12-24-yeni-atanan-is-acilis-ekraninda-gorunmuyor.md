<!-- bolum: Arayüz -->
### Yeni atanan iş açılış ekranında görünmüyor
**Etiket:** proje=pusula-is-takip · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** pusula-is-takip `src/components/FocusQueue.jsx` (Benim panom › Bugün) (24 Aralık 2026)
**Ne oldu:** Termini birkaç gün sonra olan tek işi olan kişi girişte "Bu görünümde iş yok" görüyordu.
**Kök neden:** Boş durum metni süzgecin sonucunu anlatıyordu, kişinin durumunu değil; süzgecin dışında kalan açık iş hiç anılmıyordu.
**Nasıl yakalandı:** Denetimde yeni üye gözüyle tek iş atanıp girildi.
**Düzeltme:** Bugün boş ve açık iş varsa "Bugün için iş yok. Sıradaki: <iş> · <termin>" ve toplam açık iş sayısı (TR/EN).
**Kural:** Süzülmüş ekranın boş durumu, süzgeç dışında iş varsa bunu ve en yakınını söyler.
**Koruma:** tests/unit/isFormu.test.js (nextOpenTask), tests/e2e/pilot.mjs
**Türdeş:** Pusula MCP App panosuna (src/shared/board.js) bakıldı: orada geciken, bugün, bu hafta bölümleri birlikte görünür ve boş metin yalnız kendi bölümünü anlatır, değişiklik gerekmedi. Zimmet ve Nabız ekranlarına bakılmadı.
**Anahtar:** boş durum, bugün, sıradaki iş, süzgeç
