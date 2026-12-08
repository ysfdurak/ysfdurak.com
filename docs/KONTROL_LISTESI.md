# Portföy kontrol listesi (tek kaynak)

Aralık 2026 turlarından çıktı. Beceriler (`proje-yasam-dongusu`, `proje-denetimi`, `guvenlik-temeli`,
`yayina-alma-kontrol-listesi`, `kullanici-gozuyle-inceleme`) maddeleri kendi içinde tekrar yazmaz, bu dosyaya bağlanır.
Her maddenin bir **kanıt komutu** ya da **otomatik koruması** vardır. "Bakıldı" demek kanıt değildir: komutun çıktısı kanıttır.

## İlke: tarama bütün portföye yapılır

Bir tarama yalnız üzerinde çalışılan depoya değil, türüne uyan **her** depoya uygulanır. Tür testin biçimini
değiştirir, kapsamı değiştirmez:

| Tür | Güvenlik | İstemci perf. | Ajan | Yük | Yedek | Ek |
|---|---|---|---|---|---|---|
| **statik** (Cloudflare Pages/Workers Assets) | haftalık | haftalık | `statik-ajan.yml` | istemci testi = yük | yok | dosya işliyorsa büyük dosya |
| **worker** (Workers + D1/KV) | haftalık | haftalık | depoda senaryo | depoda k6 (`yuk-testi.yml`) | D1 dışa aktarım | |
| **vps** (Docker, ortak sunucu) | haftalık | arayüzü varsa | depoda `tests/yuk/senaryo.py` | `ortak-yuk-testi.yml` (1000 kişi + komşu yük) | `sunucu/yedek.sh` | geri yükleme provası |
| **masaüstü** | haftalık | yok | yok | büyük veri testi | yok | Windows örneklem |
| **gizli** | kendi oturumunda | — | — | — | — | muafiyet gerekçeli |

**Kanıt:** `python3 araclar/portfoy/kapsam.py --depolar <klonlar> --hesap <hesap-listesi>` → `Tam kapsam`.
Tek envanter: `araclar/portfoy/envanter.json`. Yeni depo açılınca önce buraya girer; girmezse haftalık güvenlik
taraması "hesapta var ama envanterde yok" bulgusu verir. Muafiyet gerekçesiz olamaz; `bitis` tarihi geçen muafiyet
bulgu olur.

## Maddeler

| # | Madde | Tür | Kanıt / koruma |
|---|---|---|---|
| 1 | Lisans (PolyForm Shield 1.0.0) | tümü | `tara.py` → `lisans` |
| 2 | SECURITY.md (bildirim yolu) | tümü | `tara.py` → `security-md`; şablon `sablonlar/guvenlik/SECURITY.md` |
| 3 | DURUM.md + `durum.yml` | tümü | `kapsam.py` → `durum`; `tools/durum-kontrol.mjs` |
| 4 | Dependabot | tümü | `tara.py` → `dependabot` |
| 5 | Tek Node sürümü (26) | Node kullanan | `tara.py` → `node-surumu` |
| 6 | CSP satır içi betik yalnız SHA-256 özetiyle | arayüzlü | `tara.py` → `csp-satir-ici`; `sablonlar/guvenlik/csp-ozet.mjs` |
| 7 | `prefers-reduced-motion` | animasyonlu arayüz | `tara.py` → `azaltilmis-hareket` |
| 8 | `[hidden]{display:none!important}` | `hidden` kullanan | `tara.py` → `hidden-ezme` |
| 9 | Gizlilik bağlantısı (ölçülen demo) | ölçülen | `tara.py` → `gizlilik-baglantisi` |
| 10 | Sunucuda saat dilimi açık (`TZ`, `ZoneInfo`) | vps | `tara.py` → `saat-dilimi` |
| 11 | Ortak sözlük ("Kaynak kod" vb.) | arayüzlü | `tara.py` → `ortak-sozluk` |
| 12 | Şablon kopyası kaynakla aynı | şablon kullanan | `tara.py` → `kopya-sapma` |
| 13 | Gece yedeği + prova | vps, veri tutan | `kapsam.py` → `yedek`; `sunucu/test/yedek-sqlite.test.sh` |
| 14 | 1000 eşzamanlı kullanıcı + komşu yük | vps, worker | `kapsam.py` → `yuk`; `docs/YUK_TESTI.md` |
| 15 | Kullanıcı gibi gezen ajan (gezgin, telefon, erişim, dosya) | arayüzlü | `kapsam.py` → `ajan`; erişim personası `AXE_JS` ister (yoksa "orta kapsam" bulgusu) |
| 16 | İstemci performans bütçesi | arayüzlü | `kapsam.py` → `istemci` |
| 17 | Ölçüm kararı (ölçülür / söz / diğer) | tümü | `kapsam.py` → `olcum` |
| 18 | Zamanlanmış iş gerçekten çalışıyor | zamanlanmış işi olan | `scripts/is-izleme.mjs` (her gün, `durdu` issue'su) |

## Kural: atlanan denetim bulgudur

- Bir denetim çalışamadıysa (klon yok, `npm audit` okunamadı, `AXE_JS` yok, senaryo eskimiş) sonuç "temiz" değil,
  **"tamamlanamadı"** olur ve raporda ayrı başlıkla çıkar. Sessizce geçen denetim, hata veren denetim kadar sorundur.
- İstisna ve muafiyet **gerekçe** ve mümkünse **`bitis`** taşır. Bitişi geçen istisna korumayı bırakır, kural
  yeniden bulgu verir, rapora "süresi dolan istisna" satırı düşer. Aylık turda 30 gün içinde dolacaklar sorulur.
- **Yeniden değerlendirme tetikleri:** büyük sürüm, yeni giriş/entegrasyon, yeni sunucu, istisnanın dayandığı
  koşulun değişmesi (ör. "kurum kipinde ölçüm kapalı" artık doğru değilse).

## Kural: zamana bağlı testler

Tarih, saat, "bugün", gece sıfırlama, son kullanma, vardiya gibi zamana bağlı her mantık için:
- Saat dilimini açıkça ver (sunucu UTC'dir). Test `TZ=UTC` ve `TZ=Europe/Istanbul` altında ikisinde de geçmeli.
- Gün sınırını dene: 20:59 UTC / 23:59 TR, ay sonu, artık gün, yaz/kış (Türkiye'de yok ama kütüphane varsayabilir).
- Testte "şimdi"yi sabitle (enjekte et); gerçek saate bağlı test ara sıra kırmızı olur (Termin kararsız test kaydı).

## Bulgu etiketi: doğrulanmış / aday

Tarama ve incelemede her bulgu iki etiketten birini taşır:
- **Doğrulanmış:** kodda ya da canlıda görüldü, kanıtı var (dosya:satır, komut çıktısı, ekran görüntüsü).
- **Aday:** kalıp eşleşti ama doğrulanmadı (ör. SEO etiketi sunucuda ekleniyor olabilir). Kullanıcıya karar olarak
  sunulmadan önce doğrulanır; doğrulanamıyorsa "aday" diye açıkça yazılır. Aralık 2026'da iki aday (SEO etiketleri,
  yedek riski) doğrulamadan karar gibi sunuldu; ikisi de yanlış pozitifti (hata defteri).

## Kullanıcı gözüyle (ek maddeler)

- Aynı işin adı telefonda ve masaüstünde aynı olmalı (Aday: "Çalışma alanım" / "Çalışmam" ayrışması). Kontrol:
  390 ve 1350 px'te menü etiketlerini listele, farkı yaz.
- Ortak terimler `ortak-sozluk` kuralına girer; yeni bir ortak terim çıkınca kurala eklenir.
- Ölçülen demo: gizlilik bağlantısı görünür yerde (madde 9).
