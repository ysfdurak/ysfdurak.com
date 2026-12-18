# Tanıtım videosu üreticisi

Canlıya çıkan her projeye TR/EN tanıtım videosu ve kısa döngü üretir. Kaynak olarak yalnız sitedeki bilgiyi kullanır:

- `src/data/projects.ts`: ad, kategori, slogan (`tagline`), “Ne yapar?” maddeleri (`solution`), ortam etiketi, adres, MCP
- `shots`: projenin gerçek ekran görüntüleri (ilk üçü; TR ve EN ayrı) ve açıklamaları (`Başlık: açıklama` biçiminde)

## Ne üretir?

| Dosya | Boyut | İçerik |
| --- | --- | --- |
| `public/video/<slug>-tanitim-tr.mp4`, `<slug>-promo-en.mp4` | 1080×1920, ~28 sn, müzikli | Açılış → 3 ekran görüntüsü (yavaş kaydırma) → Ne yapar? → adres |
| `public/video/<slug>-dongu-tr.mp4`, `<slug>-loop-en.mp4` | 1280×720, 10 sn, sessiz | Proje sayfasının üstündeki döngü |
| aynı adla `.webp` | | Kapak görselleri |

Sonra `projects.ts`'te projenin `og`/`ogEn` satırının altına `video` bloğunu ekler. Video bloğu zaten olan projeye dokunmaz.

## Otomatik çalışma

`.github/workflows/tanitim-videosu.yml`: `main`'e `projects.ts` ya da `public/img/` değişikliği gelince videosu eksik proje var mı bakar; varsa üretir ve inceleme için PR açar. Videoyu yeniden üretmek için projenin `video` bloğunu silip iş akışını elle çalıştır.

Proje sayfası yayına hazırlanırken dikkat: ekran görüntüsü açıklamaları `Başlık: açıklama` biçiminde ve ilk cümlesi kısa olsun; video sahne başlıkları bunlardan çıkıyor.

## Elle çalıştırma

```bash
python3 araclar/tanitim/uret.py --kare kiyas      # yalnız kontrol kareleri: /tmp/tanitim_<slug>_<dil>_<sn>.png
python3 araclar/tanitim/uret.py kiyas             # tek proje
python3 araclar/tanitim/uret.py --eksik           # videosu olmayan bütün canlı projeler
python3 araclar/tanitim/uret.py --yalniz-tr kiyas # yalnız Türkçe video ve döngü (Türkçe ekran yenilenince; --yalniz-en İngilizce için)
```

Gerekenler: Node 22+, Python 3 (`playwright`, `numpy`), ffmpeg, Inter yazı tipi (`fonts-inter`).

Elle hazırlanmış, gerçek ölçümlü tanıtımlar (Video İş Etüdü, Duruş vb.) bu araçla üzerine yazılmaz. Video İş Etüdü tanıtımının kaynağı: `is-etudu/`, Duruş'unki: `durus/`.

Duruş'un arayüzü değişince:

```bash
python3 araclar/tanitim/durus/cek.py ../durus-ergonomi /tmp/durus-ekran   # görüntüyü uygulamaya taratır, ekranları ve sayıları çeker
python3 araclar/tanitim/durus/uret.py /tmp/durus-ekran --kare 11,18,28   # kontrol kareleri
python3 araclar/tanitim/durus/uret.py /tmp/durus-ekran                    # public/video/durus-* (TR/EN tanıtım, döngü, kapak)
python3 scripts/rehber_ekranlari.py ../durus-ergonomi                     # rehber ve proje sayfası görselleri
```

## Konu anlatımı (YouTube)

`anlatim/reba.py`: "REBA nasıl hesaplanır?" (TR/EN, 1920×1080, ~92 sn). Ekranları Duruş'tan kendisi çeker, puanları ekrandan okur; Duruş değişince yeniden çalıştırmak yeter. Video depoya konmaz (YouTube'a yüklenir); yanında bölüm zamanları ve kapak görseli üretir.

```bash
python3 araclar/tanitim/anlatim/reba.py ../durus-ergonomi /tmp/anlatim --kare   # yalnız sahne görüntüleri
python3 araclar/tanitim/anlatim/reba.py ../durus-ergonomi /tmp/anlatim
```
