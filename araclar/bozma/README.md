# Bozma testi

Koda bilerek tek bir yanlış yazar, projenin testlerini koşar. Testler kırmızı oluyorsa kural korunuyordur. Hepsi yeşilse o kuralı
kimse beklemiyordur. (Alandaki adı: mutasyon testi.)

Hoyrat testinin eşidir: **hoyrat uygulamayı** kötü kullanır, **bozma testi testlerin kendisini** sınar.

**Neden (31 Aralık 2026):** Emanet'in 506 testi yeşildi. 50 iş kuralı tek tek bozuldu, 19'unu hiçbir test görmedi: kırmızı sınırı 60
yerine 65, iznin son günü sayılmaz… Kurallar doğru çalışıyordu, bozulsalar haber veren yoktu.

## İki bölüm

| Bölüm | Ne yapar | Sonuç |
|---|---|---|
| `kural` | `tests/bozma.json`'daki her iş kuralını tek tek bozar | Korunmayan (`AÇIK`), koda uymayan (`BAYAT`) ya da testi atlanan (`DENETLENEMEDİ`) kural kırmızıdır |
| `rastgele` | Seçili dosyalarda her hafta başka yerlere küçük yanlış yazar (`>=` → `>`, `ve` → `veya`) | Rapordur, kırmızı yapmaz: bir kısmı davranışı değiştirmez, onu insan ayırır |

Rastgele bölümde `AÇIK` çıkan satır gerçek bir kuralsa testi yazılır ve kural listesine taşınır.

## Ne zaman koşar

- **Haftalık:** projedeki `.github/workflows/bozma.yml`, bu depodaki ortak `bozma.yml`'ı çağırır (saat: `sunucu/tetik/takvim.txt`).
- **Kural listesi değişince:** aynı iş akışı o PR'da da koşar.
- **Her PR'da:** `portfoy-kurallari.yml` yalnız `--bayat` bakar (test koşmaz): kod değişince listede kalan eski metin o PR'da görünür.
- Projeye araç **kopyalanmaz**; yalnız kural listesi ve çağıran iş akışı durur.

## Projeye ekleme

1. **Kuralları koddan değil işten seç.** "Bu asla olmamalı" denen cümleler: izinli kişiye iş gitmez, amir kendi işini kapatamaz, tam
   sınır günü geç sayılmaz. Kapsam belgesi, `docs/PROJE.md`, yetki tablosu ve hata defteri kaynaktır. 30-50 kural yeterli.
2. `tests/bozma.json` yaz:

```json
{
 "komut": "npm test",
 "hizli": "node --test tests/kural-sinirlari.test.js tests/kurallar.test.js",
 "rastgele": {"kaynak": ["src/cekirdek/*.js"]},
 "kurallar": [
  {"id": "kontrol-son-gun", "dosya": "src/cekirdek/kurallar.js", "eski": "kalanGun < 0", "yeni": "kalanGun <= 0", "kural": "Kontrolün son günü henüz geçmiş sayılmaz"}
 ]
}
```

   - `komut`: testleri koşar; temiz kodda yeşil olmalı, yoksa sonuç "denetlenemedi" (çıkış 2) olur.
   - `hizli` (isteğe bağlı): önce bu koşar; yakalarsa bütün takım koşmaz.
   - `eski`: dosyada **tam bir kez** geçen metin. Kod değişip uymazsa kural `BAYAT` olur ve güncellenir, silinmez.
   - `test` (kural başına, isteğe bağlı): yalnız o komut koşar. Takım yavaşsa her kurala onu yakalayan dosyayı yaz: Emanet'te 200 sn süren kural 10-30 sn'ye indi, dört dilim
     20 dakikayı aşarken üç dilim yetti.
   - `denk` (kural başına): bozmak davranışı değiştirmiyorsa gerekçesi. Aynı kural iki yerde yazılıysa olur.
   - **Atlanan test kuralı sınamaz.** Kuralın komutu temiz kodda atlanan test bildirirse (pytest `skipped`, unittest `skipped=`,
     `node --test` `skipped` ve `todo`) ya da hiç test toplanmazsa kural `DENETLENEMEDİ` olur, iş kırmızı biter (çıkış 2). Önce eksik
     kurulumu (ör. tarayıcı) çağıran iş akışının `kur` komutuna ekle. O işte hiç koşamayacak test varsa kurala onu içermeyen bir
     `test` komutu yaz. Yalnız ortamı görmek için: `bozma.py --temiz` (hiçbir şeyi bozmaz, atlanan testleri adıyla yazar).
     Düz betik gibi test sayısı yazmayan komutta araç "test sayısı okunamadı" der; orada atlamayı göremez.
3. Yerelde koş: `python3 ../ysfdurak.com/araclar/bozma/bozma.py`. `AÇIK` çıkanlara test yaz, yeniden koş.
4. Çağıran iş akışını ekle (örneği `.github/workflows/bozma.yml` başında), iş akışı ana dala girince
   `takvim.txt`'ye satır yaz (ana dalda olmayan iş tetiklenemez). Her dilim 20 dakikaya sığmalı.

## Açık çıkan kurala test yazarken

- Sınırın **tam değerini ve bir yanını** dene: 60 ve 59, son gün ve ertesi gün.
- Verinin kuralı gerçekten **zorladığından** emin ol. "Çağrı gönderene dönmez" testi vardı ama örnekteki gönderen öteki ekipte
  değildi; kural silinse de sonuç aynıydı.
- Varsayılan süreyi sabitten okuma, **elle yaz**: sabit değişince test de onunla değişir, hiçbir şey fark etmez.

## Neyi göstermez

Yalnız listedeki kuralları sınar; listede olmayan kural hakkında bir şey söylemez. Kuralın kendisinin doğru olup olmadığını da
bilmez: "sınır 60 mı olmalıydı?" sorusunun cevabı sahadadır. Komutta olmayan testler (tarayıcı, gece yükü) da hesaba girmez.

Aracın kendi testi: `python3 -m unittest araclar/bozma/test_bozma.py`.
