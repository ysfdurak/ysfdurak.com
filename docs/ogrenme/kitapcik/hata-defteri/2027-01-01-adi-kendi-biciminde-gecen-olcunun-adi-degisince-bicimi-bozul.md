<!-- bolum: Ürün ve iş mantığı -->
### Adı kendi biçiminde geçen ölçünün adı değişince biçimi bozuluyordu
**Etiket:** proje=measure-sieve · tarih=2027-01-01 · ciddiyet=yuksek · bulan=claude · uygulanir=masaustu
**Nerede:** measure-sieve `web/js/edit.js` (yayımlanmadan bulundu)
**Ne oldu:** Ölçünün adı değişince onu kullanan bütün formüller düzeltiliyor ama ölçünün kendi dinamik biçiminde ya da KPI hedefinde geçen eski adı kalıyordu; biçim bozuluyordu.
**Kök neden:** Etkilenenler "bu ölçüyü kullanan ötekiler" listesinden alınıyordu; ölçünün kendisi o listede yok.
**Nasıl yakalandı:** 1.501 gerçek modelde ad değiştirilip model yeniden çözümlendi ve kopan bağ sayısı karşılaştırıldı.
**Düzeltme:** Ölçünün kendi ek alanları da denetlenir; ad orada geçiyorsa değişiklik yapılmaz ve nedeni yazar.
**Kural:** Bir adı değiştiren işlem, sahibinin kendi alanlarına da bakar; doğrulama "yeniden çözümle ve bağ sayısını karşılaştır" ile yapılır.
**Koruma:** measure-sieve `tests/duzenle.test.mjs` ("etkisi görülemeyen ad değişikliği yapılmaz") ve gerçek Power BI Desktop denemesi `desktop-dugmesi/test/windows-denemesi.ps1`. ortak: yok: başka projede ad değiştiren işlem yok
**Türdeş:** destek-merkezi, durus-ergonomi, video-zaman-etudu, butce-sapmasi-rapor-otomasyonu, ShiftFlow, otopano: dosyadaki bir adı başvurularıyla birlikte değiştiren işlem yok. ShiftFlow sütun adını adım olarak değiştirir, sonraki adımlar yeni adı kullanır; ötekiler dosya adı ya da kitaplık. Arama `git grep -E "yeniden ?adland|rename(Column|Refs|Measure)|\.rename\("`: destek-merkezi@3ca3eea20c: 0 dosya eşleşti · durus-ergonomi@f5f832ccf2: 2 dosya eşleşti (lib/pose/pose_solution_simd_wasm_bin.js, lib/pose/pose_solution_wasm_bin.js) · video-zaman-etudu@670abf1337: 0 dosya eşleşti · butce-sapmasi-rapor-otomasyonu@d24af936c0: 3 dosya eşleşti (demo/pyodide/314.0.7/pyodide.asm.mjs, python/jobs.py, python/tanimlar.py) · ShiftFlow@f9078bf968: 8 dosya eşleşti (shiftflow/engine/operations.py, shiftflow/engine/session.py, shiftflow/ui/main_window.py …) · otopano@94e6173f81: 0 dosya eşleşti
**Anahtar:** ad değiştirme, dinamik biçim, KPI, öz başvuru, ölçü
