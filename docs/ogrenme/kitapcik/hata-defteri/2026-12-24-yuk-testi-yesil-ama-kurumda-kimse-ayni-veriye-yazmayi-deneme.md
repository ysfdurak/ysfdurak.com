<!-- bolum: Ürün ve iş mantığı -->
### Yük testi yeşil ama kurumda kimse aynı veriye yazmayı denememiş
**Etiket:** proje=destek-merkezi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** destek-merkezi `tools/yuk-testi/senaryo.js`, `lib/domain.mjs` (`scoped`), `server/store.mjs` (`save`) (24 Aralık 2026)
**Ne oldu:** Gece testindeki 1000 sanal kullanıcının her biri kendi demo alanını açıyordu. Aynı alanda çalışan 10 kişiden 8'inin kaydedemediği (DST-01) bu testte görünmedi.
**Kök neden:** Senaryo canlı demodan türetilmişti; demoda alan kişiye özeldir, kurumda ortaktır. Ortak veride asıl yük eşzamanlı yazma ve büyüyen durumdur.
**Nasıl yakalandı:** Portföy denetiminde senaryo okunarak. Yeni senaryo ilk koşusunda iki yavaşlık daha buldu: bölüm yetkilisinin her isteği bütün kurumun mesaisini hesaplıyordu, her kayıt 42 bin değişmeyen satırı metne çeviriyordu.
**Düzeltme:** `tools/yuk-testi/kurum.mjs`: tek kurum, 12.000 kayıt, 50 yetkili aynı 10 dakikada. Tek hata ya da kayıp kayıt kırmızıdır. İki yavaşlık giderildi (kaydetme 228 → 75 ms).
**Kural:** Yük testi, verinin gerçekte paylaşıldığı biçimde kurulur. Kişiye özel demo alanıyla alınan sonuç kurum kapasitesi diye yazılmaz. Ölçüt yalnız süre değil: "kaydedildi" denen kayıt sayısı veritabanıyla karşılaştırılır.
**Koruma:** tools/yuk-testi/kurum.mjs, .github/workflows/kurum-yuku.yml (eski tek sürüm kuralı geri konunca 409'larla kırmızı verdiği denendi)
**Türdeş:** İvme'nin tek kurum yük testi ayrı (tools/yuk-kurum-tohum.mjs dosyası var, koşulmadı). Demo alanı kişiye özel öteki projelerin senaryolarına bakılmadı.
**Anahtar:** yük testi, eşzamanlı kayıt, tek kurum, 409, kör nokta, kapasite
