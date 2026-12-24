<!-- bolum: Sunucu, yük ve yayın -->
### Yeni sürüm çıktı, kurulu programlara giden liste eski kaldı
**Etiket:** proje=destek-merkezi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ysfdurak.com · `sunucu/olcum/surumler.json`
**Ne oldu:** Destek Merkezi 1.10.0 yayımlandı, liste 1.9.0'da kaldı. Sürüm kontrolünü açmış 1.9.0 kullanan bir kuruma yeni sürüm haberi gitmezdi.
**Kök neden:** Liste ayrı depoda ve elle güncelleniyor; sürüm yayını onu kendiliğinden değiştirmiyor, geride kaldığını da hiçbir denetim görmüyordu.
**Nasıl yakalandı:** Kullanıcı "indirenlere güncel sürüm bilgisi gidiyor mu" diye sorunca liste depodaki sürümle karşılaştırıldı.
**Düzeltme:** Liste 1.10.0'a çekildi; haftalık tarama listeyi deponun `package.json` sürümüyle ve sürüm adresiyle karşılaştırır.
**Kural:** Kullanıcıya "yeni sürüm var" diyen her kayıt, sürümün kendisiyle otomatik karşılaştırılır.
**Koruma:** `araclar/portfoy/test_sayilar.py` (site kontrolü iş akışı); denetim `araclar/portfoy/sayilar.py` ile haftalık güvenlik taramasında
**Türdeş:** İvme aynı listede ve güncel (2.3.0). Duruş son sürümü doğrudan GitHub'dan okuduğu için geri kalmaz.
**Anahtar:** surumler.json, sürüm kontrolü, güncelleme bildirimi, yeni sürüm, kurulum
