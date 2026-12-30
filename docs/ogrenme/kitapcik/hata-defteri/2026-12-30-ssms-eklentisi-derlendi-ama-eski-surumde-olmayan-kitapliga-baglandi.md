<!-- bolum: Sunucu, yük ve yayın -->
### SSMS eklentisi derlendi ama eski SSMS'te olmayan kitaplığa bağlandı
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=masaustu
**Nerede:** sorgu-haritasi, `ssms-eklenti/QueryMap.Ssms.csproj` (yayımlanmadan bulundu)
**Ne oldu:** SSMS 18 derlemesi hatasızdı, eklenti yüklendi ve panel açıldı; sorgu hiç okunamadı: "CoreUtility, Version=16.0.0.0 bulunamadı".
**Kök neden:** 15.9.3 sürümlü SDK paketi, düzenleyici paketlerini kendiliğinden 16.x'e yükseltiyor; SSMS 18'de yalnız 15.x var.
**Nasıl yakalandı:** GitHub'ın Windows makinesinde gerçek SSMS 18 kurulup panel açıldı, SSMS günlüğü okundu.
**Düzeltme:** Düzenleyici paketleri 15.8.525'e sabitlendi.
**Kural:** Ana programın içinde çalışan eklenti, desteklenen en eski sürümde açılıp kullanılmadan "çalışıyor" sayılmaz; derlenmesi kanıt değildir.
**Koruma:** sorgu-haritasi `ssms-eklenti/derle.ps1` 15.x'ten yeni Visual Studio başvurusunda durur; `tests/ekran/ssms_duman.py` gerçek SSMS 18 ve 22'de koşar (`ssms-eklenti.yml`).
**Türdeş:** VS Code eklentisi: en eski sürüm `engines.vscode` ile bildirilir, aynı bağlanma yolu yok.
**Anahtar:** SSMS, VSIX, SDK, CoreUtility, sürüm sabitleme
