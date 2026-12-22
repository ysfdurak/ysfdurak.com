# Ortak arayüz sözlüğü ve kabuk

Sayı alanı koruması ve boş durumun ortak kodu: [`sablonlar/ortak-cati/arayuz.mjs`](../sablonlar/ortak-cati/README.md).

Aralık 2026 portföy taramasında 26 uygulamada aynı şeyin farklı adlarla göründüğü bulundu ("Kaynak kodu" / "Kaynak kod",
"Geri bildirim" / "Sorun bildir", dil düğmesi "English" / "TR EN" / yok, alt bilgi var / yok). Ziyaretçi projeden projeye
geçtiğinde aynı yerde aynı sözcüğü görmeli. Bu belge tek kaynaktır; `araclar/guvenlik/tara.py` içindeki `ortak-sozluk`
kuralı haftalık taramada yasak biçimleri yakalar.

## 1. Sözlük (arayüzde görünen metin)

| Kavram | Kullan | Kullanma | Not |
|---|---|---|---|
| Depo bağlantısı | **Kaynak kod** | Kaynak kodu, GitHub, Source | İngilizce arayüzde *Source code* |
| Genel görüş formu | **Geri bildirim** | Görüş bildir | İngilizcede *Feedback* |
| Belirli bir içerikteki (ders, soru) hatayı bildirme | **Sorun bildir** | Hata bildir | Geri bildirimden ayrı iş: o içerik için kayıt açar (`araclar/portfoy/sozluk.json`, 9 Aralık 2026) |
| Claude bağlantısı | **Claude ile kullan (MCP)** | MCP, Claude'a bağla | MCP'si olan her projede başlıkta |
| Dil düğmesi (Türkçe arayüzde) | **English** | EN, TR EN, İngilizce | İngilizce arayüzde *Türkçe* |
| Örnek veriyle açılış | **Örnek veriyle dene** | Demo, Örnek veri | Etiket: **Örnek veri** rozeti |
| Deneme alanı bandı | **Deneme alanı: kayıtların yalnız sana görünür, N saatte silinir.** | | Sunucu projelerinde |
| Bağlantı hatası | **Bağlantı yok; kaydedilmedi. Tekrar dene.** | Failed to fetch, Ağ hatası | Ajan `baglanti` personası denetler |
| Gizlilik | **Gizlilik** | KVKK, Privacy | Alt bilgide |
| Lisans | **PolyForm Shield 1.0.0** (açık kaynak araçlarda **Apache-2.0**) | Lisans: …, License | Alt bilgide |

Rol adları (Masam, Gündemim, Vardiya, Bugün) projenin kendi işine bağlıdır; burada zorlanmaz. Kişisel başlangıç ekranının
adının birleştirilmesi ayrı bir karardır (karar listesi, Aralık 2026).

## 2. Alt bilgi (her uygulamada aynı sıra)

```
<Proje adı> · Yusuf Durak · PolyForm Shield 1.0.0 · Kaynak kod · Gizlilik · ysfdurak.com
```

Projeye özgü uyarı (ör. "Kalkan bir İSG uzmanının yerine geçmez", "Veri sentetiktir") bu satırın **üstünde** ayrı paragraf olur.

## 3. Başlık (sağ üst, soldan sağa)

`[Claude ile kullan (MCP)]  [Kaynak kod]  [English]` — MCP'siz projede ilki yok. Telefonda üçü de "Menü" altına girebilir.

## 4. Görsel tokenlar

`sablonlar/ortak-arayuz/ortak.css` üç aileyi tanımlar (araçlar, saha uygulamaları, Kesit). Yeni proje kendi ailesinin
tokenlarıyla başlar; var olan projelerin geçişi görünümü değiştirdiği için karar listesindedir.

| Aile | Projeler | Yazı | Zemin |
|---|---|---|---|
| Araç | Kıyas, Sorgu Haritası, Sentetik, Teşvik, Measure Sieve, Sırdaş, Duruş, Zaman Etüdü, Bütçe | IBM Plex Sans | `#edf2f4` |
| Saha | Kalkan, Zimmet, Nabız, Arıza Defteri, Emanet, Termin, Diyalog, Destek, Pusula | system-ui | `#f4f3ef` |
| Kesit | Kesit SQL, Power BI, Python, İstatistik, Excel, merkez | IBM Plex Sans | `#eef1f4` |

## 5. Denetim

- `tara.py` · `ortak-sozluk`: yasak biçimler (düşük önem; haftalık taramada görünür).
- `tara.py` · `csp-satir-ici`: satır içi betiğe izin veren CSP (düşük önem).
- `tara.py` · `kopya-sapma`: `Kaynak: ysfdurak.com/sablonlar/…` satırı taşıyan dosya kaynağından ayrıldıysa (orta önem).
