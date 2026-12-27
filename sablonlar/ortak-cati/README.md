# Ortak çatı: paket 2–6

Projelerde tekrar eden küçük işlerin tek kaynağı (`docs/YOL_HARITASI.md` "Ortak çatı", 19 Aralık 2026 kararı). Paket 1 (içe
aktarma) `sablonlar/ice-aktarma/` altındadır.

| Paket | Dosya | Ne verir | Kural |
|---|---|---|---|
| 2 Arayüz | `arayuz.mjs` | `sayiAlaniKoru()`, `bosDurum({baslik, aciklama, dugme, tikla})` | Odaktaki sayı alanı fare tekerleğiyle değişmez. Boş liste, ne yapılacağını söyler |
| 3 Tarih | `zaman.mjs`, `zaman.py` | `trGunu`, `yerelGun`, `trSaati`, `trAni`, `trIso`, `gunOku`, `gunYaz`, `gunEkle`, `gunFarki`, `ayEkle`, `vardiyaGunu` | "Bugün" UTC günü değildir (aşağıda). Ay sonu: 31 Ocak + 1 ay = 28 Şubat, sonraki ay yine 31 |
| 3b Saat dilimi | `saat-dilimi.mjs` (`--klasik`: `OrtakSaat`) | `saatDilimiKur`, `saatDilimi`, `kurulumGunu`, `kurulumSaati`, `kurulumYerel`, `kurulumAni`, `gunAraligi`, `gunSonu` | Yurt dışında da kurulabilen çok kullanıcılı üründe `trGunu` yerine: gün, gecikme ve rapor kurulumun ayarındaki saate göre kesilir (varsayılan Türkiye) |
| 4 Arama | `metin.mjs`, `metin.py` | `ara`, `katla`, `adAnahtari`, `adBul`, `bulunamadi` | I/ı/İ/i ve aksan farkı aramayı bozmaz. Bilinmeyen değerde boş liste değil, "bunu mu demek istediniz" |
| 5 MCP kapısı | `mcp-kapisi.mjs` | `ozet`, `sunulanAnahtar`, `anahtarBul`, `sayfala`, `veriNotu`, `ciftKayitPenceresi` | Anahtar bellekte özet olarak durur; kesilen yanıt toplamı söyler (`docs/MCP_TURU.md`) |
| 6 Rol ve yetki | `rol-yetki.mjs` | `ROLLER`, `gorur`, `gorunenler`, `YetkiHatasi`, `denemeSayaci` | `docs/ROLLER.md` tablosunun kodu. **Hazır parça: hiçbir projeye takılmadı** |

## Hangi "bugün"?

- **`trGunu()`**: sunucuda ya da birden çok kişinin gördüğü kayıtta. Sunucunun saat dilimi ne olursa olsun Türkiye günüdür.
- **`yerelGun()`**: verisi yalnız kullanıcının cihazında duran araçta (indirilen dosyanın adı, rapor tarihi, günlük seri).
- `new Date().toISOString().slice(0, 10)` kullanılmaz: UTC günüdür, Türkiye'de 00.00–03.00 arasında bir gün geridedir.

`Intl` bilerek kullanılmadı: her çağrıda nesne kurmak liste ekranlarını yavaşlatıyordu. Türkiye 2016'dan beri sabit UTC+3;
bu değişirse tek yer burasıdır.

**Arayüz dili saat dilimi değildir.** İngilizce kullanan kurum Türkiye'de olabilir; saat ayrı bir ayardır (27 Aralık 2026). Yalnız gün
taşıyan metin ("2026-12-31") hiçbir dilime çevrilmez, UTC olarak yazdırılır: yoksa UTC'nin gerisindeki ülkede bir gün önce görünür.

## Projeye kopyalama

```bash
bash sablonlar/ortak-cati/esitle.sh <arayuz|zaman|saat-dilimi|metin|mcp-kapisi|rol-yetki> <proje> <hedef yol> [--klasik]
```

Hedef `.py` ise Python eşi, `--klasik` ise modülsüz sayfa için genel nesne (`OrtakArayuz`, `OrtakZaman`, `OrtakMetin`) kopyalanır.
TypeScript projesinde `.d.mts` da gelir. Kopya elle değişmez; ayrılan kopyayı haftalık taramadaki `kopya-sapma` bildirir.
Hata burada düzeltilir (`vakalar.json`'a örnek eklenir), `node klasik-uret.mjs` çalışır, `SURUM` artar, sonra kopyalar yenilenir.

## Sınama

```bash
node --test sablonlar/ortak-cati/ortak-cati.test.mjs
python3 -m unittest sablonlar/ortak-cati/test_ortak_cati.py
```

Projelerde paketin kapsadığı hatayı `araclar/guvenlik/tara.py` arar: `utc-gun` ve `sayi-alani-tekerlek`.

## Henüz kullanılmayanlar

`bosDurum`, `ayEkle`, `vardiyaGunu`, `sayfala`, `veriNotu`, `ciftKayitPenceresi` ve rol paketi hazır ve sınanmış, ama projelerde
bu işleri şimdilik projenin kendi kodu yapıyor. Bunları değiştirmek ekranın ya da yanıtın biçimini değiştirir; proje kör teste girdiğinde
ele alınır. Rol paketi yetki kararı içerdiği için proje proje konuşulmadan takılmaz.
