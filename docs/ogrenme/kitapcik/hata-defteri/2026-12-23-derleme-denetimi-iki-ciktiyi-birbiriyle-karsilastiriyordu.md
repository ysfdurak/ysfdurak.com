<!-- bolum: Sunucu, yük ve yayın -->
### Derleme denetimi iki çıktıyı birbiriyle karşılaştırıyordu
**Etiket:** proje=otopano · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Otopano `.github/workflows/derleme.yml` (23 Aralık 2026)
**Ne oldu:** "Derlenmiş dosya güncel mi" denetimi, kaynak değişip depodaki derlenmiş dosya eski kaldığında da yeşil kalabiliyordu.
**Kök neden:** İş akışı iki kez derleyip iki çıktıyı birbiriyle karşılaştırıyordu; depodaki dosyayla karşılaştırmıyordu.
**Nasıl yakalandı:** Özet yenilenirken derleme iş akışı okununca.
**Düzeltme:** Derlemeden sonra `git diff --exit-code` ile depodaki dosyaya bakılıyor (otopano #17).
**Kural:** Güncellik denetimi, üretilen dosyayı depodakiyle karşılaştırır. Yeni denetim bir kez bilerek bozulup kırmızı verdiği görülür.
**Koruma:** `otopano/.github/workflows/derleme.yml`: derleme sonrası `git diff --exit-code`.
**Türdeş:** Yerel kopyası olan depoların iş akışlarında `cmp` ile aynı tür karşılaştırma yok.
**Anahtar:** derleme, dist, güncellik denetimi, cmp, git diff, yeşil kalan denetim
