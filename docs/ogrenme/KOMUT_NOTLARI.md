# Komut notları

Başka bir belgede yazılı olmayan, çalışırken öğrenilen komut dersleri. Hâkimiyet Atölyesi'nin "Araç ve komut defteri" soruları buraya da bağlanır. Her not aynı biçimde: ne oldu, neden, ders.

## gh pr create yerine gh api (5 Aralık 2026)

**Ne oldu:** Bir Claude oturumundan `gh pr create` ile PR açılmak istendi; `HTTP 403: GitHub GraphQL is not available` hatası geldi.

**Neden:** `gh pr create` arka planda GitHub'ın **GraphQL** API'sini kullanır. O oturumda GraphQL kapalıydı, **REST** API açıktı.

**Çözüm:** Aynı iş REST ile yapıldı:

```bash
gh api repos/ysfdurak/measure-sieve/pulls -f title='Başlık' -f head='dal-adi' -f base='main' -f body='Açıklama'
```

**REST ile GraphQL farkı:** REST'te her kaynağın kendi adresi vardır (`/repos/<sahip>/<depo>/pulls`) ve ne yapılacağını HTTP fiili söyler (GET okur, POST oluşturur, PATCH değiştirir, DELETE siler). GraphQL'de tek bir adres vardır; ne istediğini sorgunun içinde tarif edersin ve yalnız istediğin alanlar döner.

**Ders:** Üst düzey bir araç kapalıysa, aynı işi yapan daha alt düzey bir yol genelde vardır. `gh api` her REST ucunu doğrudan çağırabilir.

## ssh ysf kısaltması

Sunucu belgelerinde hem `ssh yusuf@SUNUCU_IP` hem `ssh ysf` geçer. İkincisi bir kısaltmadır: bilgisayarındaki `~/.ssh/config` dosyasında `Host ysf` adlı bir blok sunucunun adresini (`HostName`), kullanıcıyı (`User yusuf`) ve hangi anahtarın kullanılacağını (`IdentityFile`) tanımlar. Windows'ta dosya `C:\Users\<ad>\.ssh\config` yolundadır. Bloğun içeriğini kendi bilgisayarında kontrol et; sunucu adresi değişirse yalnız orayı güncellemek yeter.

## Neden önce indirip bakıyoruz: curl ile bash arasında less

Kurulum betikleri `curl -fsSL <adres> | bash` biçiminde doğrudan çalıştırılabilirdi. Bunun yerine önce dosyaya indirilir (`-o`), `less` ile içine bakılır, sonra `bash` ile çalıştırılır. Nedeni: internetten gelen bir betiği görmeden yönetici yetkisiyle çalıştırmak, o adreste ne varsa onu çalıştırmak demektir. `-f` sunucu hata verirse boş dosya yerine hata döndürür, `-sS` ilerleme çubuğunu gizleyip hatayı gösterir, `-L` yönlendirmeyi izler.

## Sağlık adresleri (7 Aralık 2026)

Sunucu güncellemesinden sonra "uygulama ayakta mı" kontrolü. Adresler koddan alındı (`server/app.js`, `src/data/projects.ts` → `health`); yeni proje eklenince bu tablo da güncellenir. `tools/komut-notlari-kontrol.mjs` her PR'da denetler: adres yolu Kaynak sütunundaki dosyada geçmeli, `src/data/projects.ts`'te `health` alanı olan her proje tabloda olmalı ve yolu aynı olmalı. Kullanıcıya komut verirken adres önce kodda aranır (hata defteri: "Kontrol komutunda yanlış adres verildi").

| Proje | Komut | Beklenen | Kaynak |
|---|---|---|---|
| Pusula | `curl -s https://pusula.ysfdurak.com/healthz` | `{"ok":true}` | `pusula-is-takip/server/app.js` |
| Emanet | `curl -s https://emanet.ysfdurak.com/healthz` | 200 | `emanet/emanet/api.py` |
| Arıza Defteri | `curl -s https://ariza.ysfdurak.com/healthz` | 200 | `ariza-defteri/server/app.js` |
| Nabız | `curl -s https://nabiz.ysfdurak.com/healthz` | 200 | `nabiz/server/app.js` |
| Termin Olasılığı | `curl -s https://termin.ysfdurak.com/healthz` | 200 | `termin-olasiligi/server/uygulama.ts` |
| Destek Merkezi | `curl -s https://destek.ysfdurak.com/healthz` | 200 | `destek-merkezi/server/main.mjs` |
| Ölçüm servisi | `curl -s https://olcum.ysfdurak.com/healthz` (eski `/saglik` da çalışır) | `{"ok":true}` | `ysfdurak.com/sunucu/olcum/src/uygulama.js` |

**401 hata değildir:** MCP adresleri (`/mcp`) anahtarsız isteğe 401 ve `WWW-Authenticate` başlığı döner; Claude bağlanırken bu cevapla giriş akışını başlatır. Ana sayfa (`/`) 200 dönmeli.

Pusula'nın yeni sürümünün sunucuda olup olmadığı:

```bash
git -C ~/pusula-is-takip log -1 --oneline
```

