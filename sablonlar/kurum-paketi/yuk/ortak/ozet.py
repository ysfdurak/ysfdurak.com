"""calistir.sh sonuçlarını tek tabloya döker: her yüklenen proje için yanıt süresi ve hata, her kap için işlemci ve bellek."""
import csv
import json
import os
import re
import sys

from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kayit_denetim import olasi_ret, uygulama_istekleri  # noqa: E402

P95_SINIRI = int(os.environ.get("YUK_P95_SINIRI", "800"))  # ms; sabah kontrolünün eşiği
# Demo alanı / ziyaretçi kopyası sınırı. Yük testinde canlıdan büyük tutulur (1000 kişiye ayrı alan açılsın diye); canlıda
# sınırın üstündeki alan hiç açılmaz. Sabah kontrolünün K2 kuralı: bu projenin KOMŞU kipindeki yavaşlık, tek kip ve -kurum
# kaydı temizse canlı sorun sayılmaz. p95 kuralı da bunu izler: orada yavaşlık not olarak yazılır, işi kırmızı yapmaz
# (24 Aralık 2026: Emanet demo komşu 5 sn; tek kip 72 ms, kurum komşu 96 ms; canlıda kopya sınırı 300, testte 5000).
ALAN_SINIRLARI = {"DEMO_MAX", "DEMO_GUEST_MAX", "DEMO_AZAMI_ALAN", "EMANET_ZIYARETCI_EN_FAZLA"}
# Disk beklemesi (hedef kabın cgroup PSI'si, io full avg10, %): sürecin bütün iş parçacıkları diski bekliyor. 25 Aralık 2026:
# Zimmet aynı kodla bir koşuda p95 24 ms (io_full en çok 6), ötekinde 700 ms ve yüzlerce düşen bağlantı (24-32) verdi; kabın
# bellek sınırında demo dosyalarının sayfaları önbellekten düşüp diskten okunuyordu. Kalkan tek kip 24 Aralık: io_full 28,
# p95 232 ms, iş yeşil bitti. Sağlıklı tek kip koşularında en çok 6 (22-25 Aralık, 17 proje); Kalkan düzeltmeden sonra 6-8,
# Zimmet'in ilk düzeltmesi 3 ve 18 (ikincisinde p95 269 ms, olay döngüsü 0,9 sn). Yüksek disk beklemesi p95 eşiği aşılmadan
# da "sınırda" demektir: aynı kod bir sonraki koşuda çöker. Tek kipte kırmızı; komşu kipinde diski komşular da kullandığı
# için not.
IO_FULL_SINIRI = float(os.environ.get("YUK_IO_FULL_SINIRI", "15"))

S = Path(os.environ["SONUC"])
proj = json.load(open(Path(os.environ["BURASI"]) / "projeler.json"))["projeler"]
kip, hedef = os.environ["KIP"], os.environ["HEDEF"]
acik, yuklu = os.environ["ACIK"].split(), os.environ["YUKLU"].split()


def mib(s: str) -> float:
    m = re.match(r"([\d.]+)\s*([KMG]i?B)", s.strip())
    if not m:
        return 0.0
    v, b = float(m.group(1)), m.group(2)
    return v / 1024 if b.startswith("K") else v * 1024 if b.startswith("G") else v


kaynak: dict[str, list[tuple[float, float]]] = {}
if (S / "kaynak.csv").exists():
    for satir in csv.reader(open(S / "kaynak.csv")):
        if len(satir) < 4:
            continue
        _, ad, cpu, mem = satir[:4]
        try:  # kap durmuşken docker stats "--" yazar; o örnek atlanır, özet yine yazılır
            c = float(cpu.strip().rstrip("%") or 0)
        except ValueError:
            continue
        kaynak.setdefault(ad, []).append((c, mib(mem.split("/")[0])))

satirlar = [f"## Yük testi · {kip} · hedef {hedef}", "", "| Proje | Kullanıcı | İstek | p50 | p95 | p99 | Hata | En çok bellek / sınır | Ort. işlemci | Kap durumu | İstemci gecikmesi p99 |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for p in acik:
    kap, mem = os.environ.get("ONEK", "") + proj[p]["kap"], proj[p]["mem"]
    k = kaynak.get(kap, [])
    enbellek = round(max((m for _, m in k), default=0))
    ortcpu = round(sum(c for c, _ in k) / len(k)) if k else 0
    durum = (S / f"durum-{p}.txt").read_text().strip() if (S / f"durum-{p}.txt").exists() else "?"
    oom = "OOM ile öldü" if durum.startswith("true") else "ayakta" if "running" in durum else durum
    o = json.load(open(S / p / "oynat.json")) if (S / p / "oynat.json").exists() else None
    if o:
        hata = f"{o['hata']} (%{o['hata_orani'] * 100:.2f})"
        satirlar.append(f"| {'**' + p + '**' if p == hedef else p} | {o['kullanici']} | {o['istek']} | {o['p50_ms']} ms | {o['p95_ms']} ms | {o['p99_ms']} ms | {hata} | {enbellek} / {mem} | %{ortcpu} | {oom} | {o.get('istemci_gecikme_ms', {}).get('p99', '?')} ms |")
    else:
        rol = "yüklenmedi" if p not in yuklu else "oynatma sonucu yok"
        satirlar.append(f"| {p} | {rol} | | | | | | {enbellek} / {mem} | %{ortcpu} | {oom} | |")
satirlar.append("")
# Kayıt uygulamaya ulaştı mı? Yalnız statik dosya içeren kayıt geçersiz ölçümdür (Emanet kurum, 19 Aralık 2026: giriş
# ekranında kalan kayıt "p95 5 ms, hata 0" gösterdi). İşaret dosyası calistir.sh'yi kırmızı bitirir.
for p in yuklu:
    hars = sorted((S / p).glob("yuk-*.har"))
    if not hars or proj[p].get("yalniz_statik"):   # sunucusu API sunmayan proje (Termin): gerekçesi projeler.json'da
        continue
    uygulama, toplam = uygulama_istekleri(hars)
    if uygulama == 0:
        satirlar += [f"**GEÇERSİZ ÖLÇÜM · {p}:** tarayıcı kaydında uygulama isteği yok ({toplam} isteğin hepsi statik dosya). "
                     "Senaryo büyük olasılıkla girişi geçemedi; bu projenin süre ve hata sayıları uygulamayı ölçmüyor.", ""]
        (S / f"gecersiz-{p}.txt").write_text(f"{toplam} statik istek, uygulama isteği yok\n")
        continue
    # Senaryo hiç adım atamadıysa (giriş takıldı) kayıt yalnız açılış isteklerinden oluşur: uygulama isteği vardır ama ölçülen
    # ekranlar değil açılıştır. Nabız kurum, 24 Aralık 2026: "12 tarayıcı, 120 sn, 0 adım" (kişi listesi boş geldi), 40.000
    # açılış isteği "Nabız kurum yükü" diye raporlandı; özet adım sayısını yanlış alandan okuduğu için görünmüyordu da.
    tj = S / p / "tarayici.json"
    try:
        adim = json.load(open(tj)).get("adim_sayisi") if tj.exists() else None
    except (OSError, ValueError):
        adim = None
    if adim == 0:
        satirlar += [f"**GEÇERSİZ ÖLÇÜM · {p}:** tarayıcı kaydında senaryo hiç adım atamadı (0 adım); kayıt yalnız açılıştan oluşuyor. "
                     "Senaryonun takıldığı yer günlükte 'başarısız:' satırında.", ""]
        (S / f"gecersiz-{p}.txt").write_text("0 adım: senaryo girişte takıldı\n")
if (S / "profil.txt").exists():
    satirlar += ["**İşlemci profili (hedef):**", "", "```", *(S / "profil.txt").read_text().splitlines()[:20], "```", ""]
for p in yuklu:
    o = json.load(open(S / p / "oynat.json")) if (S / p / "oynat.json").exists() else None
    if not o:
        continue
    hatali = sorted(((uc, sum(v["hata"].values()), v["hata"]) for uc, v in o["uclar"].items() if v["hata"]), key=lambda x: -x[1])[:5]
    if hatali:
        satirlar.append(f"**{p} hatalı uçlar:** " + "; ".join(f"`{uc}` {n} {json.dumps(h)}" for uc, n, h in hatali))
    retli = sorted(((uc, v.get("ret", 0)) for uc, v in o["uclar"].items() if v.get("ret")), key=lambda x: -x[1])[:5]
    for uc, n in olasi_ret(o["uclar"], proj[p].get("ret_alani", "")):
        satirlar.append(f"**{p} olası iş kuralı reddi (ayar eksiği olabilir):** `{uc}` {n} hatanın hepsi 409. Sunucuya çakışma ya da "
                        f"mükerrer kuralı eklendiyse projeler.json ret_alani'na `{uc.split(' ', 1)[-1]}>=409` yazılır; değilse hatadır.")
    if retli:  # kayıtta başarılı adımı sunucu iş kuralıyla reddetti (ekipman başkasında vb.); bağımlı yazmalar atlandı, hata sayılmadı
        satirlar.append(f"**{p} iş kuralı reddi (hata sayılmaz; bağımlı {o.get('atlanan', 0)} yazma gönderilmedi):** " + "; ".join(f"`{uc}` {n}" for uc, n in retli))
    # Hedef proje 1000 kişide isteklerin %1'inden fazlasını düşürüyorsa gece işi yeşil bitmez (Emanet kurum, 21 Aralık 2026:
    # %11 hata, iş yeşildi). Daha büyük sayıyla yapılan zorlama denemeleri sınır aramak içindir, sayılmaz.
    if p == hedef and o["kullanici"] <= 1000 and o["hata_orani"] > 0.01:
        satirlar += [f"**YÜKTE HATA · {p}:** isteklerin %{o['hata_orani'] * 100:.1f}'i hata verdi (sınır %1).", ""]
        (S / f"hatali-{p}.txt").write_text(f"%{o['hata_orani'] * 100:.1f} hata\n")
    if p == hedef and o["kullanici"] <= 1000:
        sorun = []
        # p95 eşiği (sabah kontrolüyle aynı, 800 ms): eskiden yalnız hata oranı işi kırmızı yapıyordu. Emanet komşu kipinde
        # p95 3-5 sn sürdüğü geceler (22-23 Aralık 2026) yeşil bitti; birleştirme kapısı (pr.sh) yeşile güvenir.
        test_ayari = sorted(ALAN_SINIRLARI & set(proj[p].get("env", {}))) if kip == "komsu" else []
        if o["p95_ms"] > P95_SINIRI and test_ayari:
            satirlar += [f"**YÜKTE YAVAŞLIK (test ayarı) · {p}:** p95 {o['p95_ms']} ms (sınır {P95_SINIRI} ms). "
                         f"{', '.join(test_ayari)} testte canlıdan büyük: canlıda olmayan alan yükü. Canlı karar tek kip ve -kurum kaydına göre.", ""]
        elif o["p95_ms"] > P95_SINIRI:
            satirlar += [f"**YÜKTE YAVAŞLIK · {p}:** p95 {o['p95_ms']} ms (sınır {P95_SINIRI} ms).", ""]
            sorun.append(f"p95 {o['p95_ms']} ms")
        io_full = 0.0
        if (S / "baski.csv").exists():
            for b in csv.DictReader(open(S / "baski.csv")):
                try:
                    io_full = max(io_full, float(b.get("io_full10") or 0))
                except ValueError:
                    continue
        if io_full >= IO_FULL_SINIRI:
            satirlar += [f"**YÜKTE DİSK BEKLEMESİ · {p}:** io full avg10 en çok %{io_full:.1f} (sınır %{IO_FULL_SINIRI:.0f}). Süreç diski "
                         "bekliyor: bellek sınırında dosya sayfaları önbellekten düşüyor olabilir; sonuç kararsız, aynı kod sonraki koşuda çökebilir."
                         + (" Komşu kipinde disk paylaşıldığı için not." if kip == "komsu" else ""), ""]
            if kip != "komsu":
                sorun.append(f"disk beklemesi %{io_full:.0f}")
        # Tekrarlı hata: bir uçta sanal kullanıcıların %5'inden çoğu hata alıyorsa oran %1'in altında kalsa da bir adım
        # bozuktur. Nabız kurum, 17-23 Aralık: açılışta 1000/1000 kullanıcıya 401 (%0,6), yedi gece bildirilmedi. Diyalog,
        # 24 Aralık: yer dolunca okunan oturum siliniyordu, ilk soruda 223 kullanıcıya 404 (%0,13); "yarısından çoğu"
        # eşiği bunu da kaçırırdı. Gece testlerinde (22-24 Aralık) bunlar dışında hiçbir uçta hata yoktu.
        # Alan sınırı testte canlıdan büyük tutulan projenin KOMŞU kipinde, aşırı yükün imzası olan tekrarlı hata (0: bağlantı
        # düştü ya da zaman aşımı; 409: zaman aşımına uğrayan yazmanın yeniden denemesi "zaten yapıldı" aldı) da yavaşlık gibi
        # nottur (28 Aralık 2026: Zimmet demo komşu üç gecede iki kez kırmızı; canlıda DEMO_MAX 200 = bellekteki alan sayısı,
        # testte 5000; aynı gece tek kip 12 ms 0 hata, kurum kaydı temiz). Başka durum kodu (5xx, 4xx) ve sistematik hata kırmızı
        # kalır; tek kip ve -kurum kaydı ayrı iş olarak yine kırmızı yapar.
        asiri_yuk = {"0", "409"}
        for uc, n, h in hatali:
            if n >= max(10, o["kullanici"] / 20):
                tur = "SİSTEMATİK HATA" if n >= o["kullanici"] / 2 else "TEKRARLI HATA"
                if test_ayari and tur == "TEKRARLI HATA" and set(h) <= asiri_yuk:
                    satirlar += [f"**TEKRARLI HATA (test ayarı) · {p}:** `{uc}` {n} hata ({json.dumps(h)}): bağlantı düşmesi ve zaman aşımı "
                                 f"sonrası yeniden deneme. {', '.join(test_ayari)} testte canlıdan büyük: canlıda olmayan alan yükü. "
                                 "Canlı karar tek kip ve -kurum kaydına göre.", ""]
                    continue
                satirlar += [f"**{tur} · {p}:** `{uc}` {n} hata ({json.dumps(h)}), {o['kullanici']} sanal kullanıcının "
                             f"%{n * 100 // o['kullanici']}'i. Oran sınırın altında olsa da bir adım bozuk.", ""]
                sorun.append(f"{uc} {tur.split()[0].lower()} {n} hata")
        # Tarayıcı kaydında aynı adım tek kipte en az iki kez düştüyse komşu yükü bahane olamaz: ya ekran ya senaryo bozuk.
        # Nabız "etiket_ac", Aralık 2026: her gece düştü, yalnız ::warning:: basıldı, iş yeşil kaldı.
        try:
            dusen = json.load(open(S / p / "tarayici.json")).get("basarisiz") or {}
        except (OSError, ValueError):
            dusen = {}
        dusen = {a: n for a, n in dusen.items() if n >= 2}
        if dusen and kip != "komsu":
            ad = ", ".join(f"{a} {n} kez" for a, n in sorted(dusen.items()))
            satirlar += [f"**SENARYO ADIMI DÜŞÜYOR · {p}:** tarayıcı kaydında {ad}. Ekranın iletisi günlükte 'başarısız:' satırında: "
                         "uygulama hatasıysa düzelt, yeni zorunlu alansa tests/yuk/senaryo.py'ye ekle.", ""]
            sorun.append(f"senaryo adımı düştü ({ad})")
        if sorun:
            onceki = (S / f"hatali-{p}.txt").read_text() if (S / f"hatali-{p}.txt").exists() else ""
            (S / f"hatali-{p}.txt").write_text((onceki.strip() + "; " if onceki.strip() else "") + ", ".join(sorun) + "\n")
    satirlar.append(f"**{p} en yavaş uçlar (p95):**")
    for uc, v in list(o["uclar"].items())[:5]:
        satirlar.append(f"- `{uc}` n={v['n']} p95 {v['p95_ms']} ms {json.dumps(v['hata']) if v['hata'] else ''}")
    t = S / p / "tarayici.json"
    if t.exists():
        try:
            tj = json.load(open(t))
            satirlar.append(f"- tarayıcı katmanı: {json.dumps({k: v for k, v in tj.items() if k in ('kullanici', 'adim_sayisi', 'basarisiz', 'hata', 'p95_ms', 'konsol_hatasi')}, ensure_ascii=False)}")
        except Exception:
            pass
    satirlar.append("")
# MCP katmanı (senaryolar/mcp.js): asistan yükü, web yüküyle aynı anda
mcp_satir = []
mcp_uyari = []
for p in acik:
    f = S / p / "mcp.json"
    if not f.exists():
        continue
    try:
        m = json.load(open(f))["metrics"]
        sure, hata = m.get("mcp_sure", {}), m.get("mcp_hata", {})
        boy = m.get("mcp_boyut", {})
        oran = hata.get("value", hata.get("rate", 0))
        # 429 hata sayılmaz (senaryolar/mcp.js); burada kalan 5xx, bozuk yanıt ya da aracın reddettiği çağrıdır. Yirmide birden
        # fazlası araç listesinin geçersiz olduğunu ya da ucun çalışmadığını gösterir (Termin, 20 Aralık 2026: %48, kimse görmedi).
        if oran > 0.05:
            mcp_uyari.append(f"**GEÇERSİZ ÖLÇÜM · {p} MCP:** çağrıların %{round(100 * oran, 1)}'i hata döndü (ayrıntı {p}/mcp.txt). projeler.json → mcp.araclar argümanlarını aracın şemasıyla karşılaştır.")
            (S / f"gecersiz-{p}-mcp.txt").write_text(f"MCP hata oranı {oran}\n")
        mcp_satir.append(f"| {p} | {int(m.get('http_reqs', {}).get('count', 0))} | {round(sure.get('med', 0))} ms | {round(sure.get('p(95)', 0))} ms | "
                         f"{round(sure.get('max', 0))} ms | %{round(100 * hata.get('value', hata.get('rate', 0)), 2)} | {int(m.get('mcp_sinir', {}).get('count', 0))} | {round(boy.get('max', 0))} |")
    except Exception as e:
        mcp_satir.append(f"| {p} | okunamadı ({e}) | | | | | | |")
if mcp_satir:
    satirlar += ["### MCP asistanları (web yüküyle aynı anda)", "", "| Proje | İstek | p50 | p95 | En uzun | Hata | 429 (sınır) | En büyük yanıt (karakter) |", "|---|---|---|---|---|---|---|---|"] + mcp_satir + [""] + [x for u in mcp_uyari for x in (u, "")]
aj = S / "ajan" / "rapor.json"
if aj.exists():
    try:
        r = json.load(open(aj))
        satirlar += [f"### Kullanıcı gibi deneyen ajan ({r.get('etiket', '')})", "",
                     f"ÖZET: {r['bulgu']} bulgu ({r['agir']} kritik/yüksek), {r['gecen']} geçen deneme, {len(r.get('bilgiler', []))} bilgi"]
        satirlar += [f"- BULGU [{b['seviye']}] ({b['persona']}) {b['baslik']}" + (f" · {b['ekran']}" if b.get("ekran") else "") for b in r["bulgular"]]
        satirlar.append("")
        if r["agir"]:
            (S / f"hatali-{hedef}-ajan.txt").write_text(f"{r['agir']} kritik/yüksek bulgu\n")
    except Exception as e:
        satirlar += [f"### Kullanıcı gibi deneyen ajan: rapor okunamadı ({e})", ""]
        (S / f"hatali-{hedef}-ajan.txt").write_text(f"ajan raporu okunamadı: {e}\n")
elif (S / "ajan.txt").exists():
    # Ajan başladı ama rapor yazmadı: çöktü ya da yarıda kaldı. Pusula'da (24 Aralık 2026) aynı durum yalnız "özet yok"
    # satırıyla yeşil geçti; ajan iki hafta kör kalabilirdi. Rapor yoksa iş kırmızı, son satırlar özete.
    son = (S / "ajan.txt").read_text(errors="replace").strip().splitlines()[-5:]
    satirlar += ["### Kullanıcı gibi deneyen ajan: RAPOR YOK, ajan çöktü ya da yarıda kaldı (ajan.txt)", ""] + [f"    {x}" for x in son] + [""]
    (S / f"hatali-{hedef}-ajan.txt").write_text("ajan rapor üretmedi\n")
(S / "ozet.md").write_text("\n".join(satirlar) + "\n")
(S / "ozet.json").write_text(json.dumps({"kip": kip, "hedef": hedef}, ensure_ascii=False))
