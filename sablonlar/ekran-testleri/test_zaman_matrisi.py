"""Zaman matrisinin sınavı: anlar listesi doğru ve tekrarlanabilir mi; bilerek tarihe bağlı bozulmuş sayfada her hata türünü
buluyor, düzgün sayfada susuyor mu. Tarayıcı bölümü Playwright Chromium ister."""
import contextlib
import datetime as dt
import io
import json
import sys
import tempfile
import threading
import unittest
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).parent))
import zaman_matrisi as zm

TABAN = dt.date(2026, 12, 25)


class Anlar(unittest.TestCase):
    def setUp(self):
        self.l = zm.anlar(TABAN, 7, simdi=False)
        self.ad = {a: z for z in self.l for a in z["ad"].split(" = ")}

    def test_tekrarlanabilir_ve_tohuma_bagli(self):
        self.assertEqual([z["an"] for z in self.l], [z["an"] for z in zm.anlar(TABAN, 7, simdi=False)])
        self.assertNotEqual([z["an"] for z in self.l], [z["an"] for z in zm.anlar(TABAN, 8, simdi=False)])

    def test_en_az_14_farkli_rastgele_gun_ve_haftanin_her_gunu(self):
        r = [z["an"] for z in self.l if z["ad"].startswith("rastgele")]
        self.assertGreaterEqual(len({a.date() for a in r}), 14)
        self.assertTrue(all(abs((a.date() - TABAN).days) <= 365 for a in r))
        with self.assertRaises(ValueError):
            zm.anlar(TABAN, gun_adedi=7)

    def test_takvim_sinirlari(self):
        a = lambda ad: self.ad[ad]["an"]
        self.assertEqual(a("ay sonu 23:59").replace(tzinfo=None), dt.datetime(2026, 12, 31, 23, 59))
        self.assertEqual(a("ay başı 00:01").replace(tzinfo=None), dt.datetime(2027, 1, 1, 0, 1))
        self.assertEqual(a("Şubat sonu 23:59").date(), dt.date(2026, 2, 28))
        self.assertEqual(a("artık gün 29 Şubat").date(), dt.date(2028, 2, 29))
        self.assertEqual(a("yılbaşı 00:00:30").date(), dt.date(2027, 1, 1))
        self.assertEqual(a("Pazartesi 00:01").weekday(), 0)
        self.assertEqual(a("Pazar 23:59").weekday(), 6)
        self.assertEqual(a("gece yarısı +1 dk") - a("gece yarısı -1 dk"), dt.timedelta(minutes=2))
        self.assertTrue(self.ad["gece yarısı -1 dk"]["gecis"] and self.ad["yıl sonu 23:59"]["gecis"])
        self.assertGreater(a("boş dönem: 3 yıl sonra").year, 2028)

    def test_turkiye_saati_ve_utc_gun_farki(self):
        tr = self.ad["UTC gün farkı (TR 01:30)"]["an"]
        self.assertEqual(tr.utcoffset(), dt.timedelta(hours=3))
        self.assertNotEqual(tr.date(), tr.astimezone(ZoneInfo("UTC")).date())
        u = self.ad["UTC saat dilimli cihaz (TR 01:30)"]
        self.assertEqual((u["dilim"], u["an"]), ("UTC", tr))

    def test_vardiya_saatleri_ayardan(self):
        l = {z["ad"]: z["an"] for z in zm.anlar(TABAN, 7, vardiyalar=("07:30",), simdi=False)}
        self.assertEqual(l["vardiya 07:30 -1 dk"].strftime("%H:%M"), "07:29")
        self.assertEqual(l["vardiya 07:30 +1 dk"].strftime("%H:%M"), "07:31")

    def test_tek_an(self):
        z, = zm.tek_an("2026-12-31T23:59")
        self.assertTrue(z["gecis"])
        self.assertEqual(z["an"].utcoffset(), dt.timedelta(hours=3))


# Tarihe bağlı bozuk sayfa: her satır gerçek bir portföy hatasının küçültülmüşü. bozuk=false iken aynı sayfa düzgündür.
SAYFA = """<!doctype html><meta charset=utf-8><main><h1>Pano</h1><p id=oyun></p><p id=yas></p><p id=yarin></p>
<section id=pareto-kutu><h2>Son 24 saat kayıplar</h2><ul id=pareto></ul></section><p id=durum></p></main><script>
const bozuk = %(bozuk)s, simdi = new Date(), gunNo = Math.floor(Date.now() / 864e5);
// Kıvılcım: günün karışımı tarihe göre seçiliyor, yüklenmemiş oyuna denk gelen günde hata
const oyunlar = bozuk ? ['hafiza', 'dikkat', undefined] : ['hafiza', 'dikkat', 'hiz'];
oyun.textContent = 'Günün oyunu: ' + oyunlar[gunNo %% 3].toUpperCase();
// Emanet: veri sabah 08:00'den, gece yarısından sonra yaş eksi
const yasSaat = simdi.getHours() - 8;
yas.textContent = 'En eski açık çağrı: ' + (bozuk ? yasSaat : Math.max(0, yasSaat)) + ' saat';
// Ay sonunda gün+1 ile kurulan tarih
const y = simdi.getFullYear(), a = simdi.getMonth() + 1, g = simdi.getDate(), p = n => String(n).padStart(2, '0');
const yr = bozuk ? new Date(`${y}-${p(a)}-${p(g + 1)}T00:00`) : new Date(y, a - 1, g + 1);
yarin.textContent = 'Yarın: ' + yr.toLocaleDateString('tr-TR');
// Arıza Defteri: son 24 saat; kayıpsız günde Pareto boş ve sessiz
const kayitlar = [Date.parse('2026-06-15T10:00:00+03:00')].filter(t => Date.now() - t < 864e5 && t <= Date.now());
if (kayitlar.length) kayitlar.forEach(t => { const li = document.createElement('li'); li.textContent = 'Kayıp'; pareto.append(li) });
else if (!bozuk) pareto.insertAdjacentHTML('afterend', '<p class=bos>Bu dönemde kayıp yok</p>');
// Pazar günü olmayan dosyayı okur (okuma 404)
fetch(bozuk && simdi.getDay() === 0 ? 'pazar.json' : 'veri.json').then(r => r.json()).then(v => durum.textContent = 'Kayıt ' + v.n);
// Gece yarısı geçerken açık sayfa (Emanet #93)
setInterval(() => { if (new Date().getDate() !== g) { if (bozuk) throw new Error('gün değişti, pano yenilenemedi'); durum.textContent = 'Yeni gün' } }, 30000);
</script>"""


class Sunucu(BaseHTTPRequestHandler):
    bozuk, saat = True, []

    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path.startswith("/__test/saat"):
            Sunucu.saat.append(self.path)
            d, govde, tur = 200, b"ok", "text/plain"
        elif self.path.startswith("/veri.json"):
            d, govde, tur = 200, b'{"n": 3}', "application/json"
        elif self.path.endswith(".json"):
            d, govde, tur = 404, b"{}", "application/json"
        else:
            d, govde, tur = 200, (SAYFA % {"bozuk": json.dumps(self.bozuk)}).encode(), "text/html"
        self.send_response(d)
        self.send_header("content-type", tur + "; charset=utf-8")
        self.send_header("content-length", str(len(govde)))
        self.end_headers()
        self.wfile.write(govde)


def kos(bozuk, *ek, zaman=None):
    Sunucu.bozuk = bozuk
    h = ThreadingHTTPServer(("127.0.0.1", 0), Sunucu)
    threading.Thread(target=h.serve_forever, daemon=True).start()
    ayar = {"bekle_ms": 150, "adim_ms": 50, "duzen": ["#pano"],
            "zaman": zaman if zaman is not None else {"donemli": [{"ad": "Pareto", "kap": "#pareto-kutu"}]}}
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(ayar, f)
    cikti = io.StringIO()
    argv = ["zaman_matrisi.py", "--adres", f"http://127.0.0.1:{h.server_port}/", "--ayar", f.name, "--taban", "2026-12-25", *ek]
    with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(cikti):
        kod = zm.main()
    h.shutdown()
    h.server_close()
    return kod, cikti.getvalue()


@unittest.skipIf(zm.sync_playwright is None, "Playwright yok")
class Tarayici(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bozuk = kos(True)
        cls.duzgun = kos(False)

    def test_bozuk_sayfada_her_tur(self):
        kod, c = self.bozuk
        self.assertEqual(kod, 1, c)
        for parca in ("sayfa hatası: Cannot read properties of undefined", "eksi süre", "ekranda 'Invalid Date'", "Pareto: dönem boş ama boş durum metni yok",
                      "GET /pazar.json → 404", "(sınır geçerken): sayfa hatası: Error: gün değişti"):
            self.assertIn(parca, c)

    def test_gune_bagli_hata_yalniz_bazi_gunlerde(self):
        # Kıvılcım dersi: tek günlük PR koşusu görmez; matris kaç günde düştüğünü yazar
        satir = next(x for x in self.bozuk[1].splitlines() if "toUpperCase" in x)
        n, toplam = map(int, satir.split(" — ")[1].split(" anda")[0].split("/"))
        self.assertTrue(0 < n < toplam, satir)

    def test_duzgun_sayfa_sessiz(self):
        kod, c = self.duzgun
        self.assertEqual(kod, 0, c)
        self.assertIn("DÖNEM Pareto: 0 anda dolu", c)
        self.assertIn("ÖZET", c)

    def test_tek_an_tekrari_ve_yok(self):
        kod, c = kos(True, "--an", "2026-12-31T23:59")
        self.assertEqual(kod, 1)
        self.assertIn("Invalid Date", c)
        kod, c = kos(True, zaman={})
        self.assertEqual(kod, 1)   # zaman bölümü boşsa duzen listesiyle koşar

    def test_kural_anı_gorur(self):
        kural = {"kurallar": [{"ad": "gün", "js": "z => z.gun === new Date().toLocaleDateString('sv-SE') || 'tarayıcı günü ' + z.gun"}]}
        kod, c = kos(False, "--an", "2026-06-01T01:30", zaman=kural)
        self.assertEqual(kod, 0, c)


@unittest.skipIf(zm.sync_playwright is None, "Playwright yok")
class Ayar(unittest.TestCase):
    def test_sunucu_saati_her_anda_cagrilir(self):
        Sunucu.saat = []
        kod, c = kos(False, "--an", "2026-06-01T01:30", zaman={"sunucu": {"adres": "/__test/saat?an={iso}&uret={uret}"}})
        self.assertEqual(kod, 0, c)
        self.assertEqual(Sunucu.saat, ["/__test/saat?an=2026-06-01T01%3A30%3A00%2B03%3A00&uret=1"])

    def test_donemli_ekran_verilince_alan_yoksa_bulgu(self):
        kod, c = kos(False, "--an", "2026-06-01T12:00", zaman={"donemli": [{"ad": "Liste", "ekran": "#pano", "kap": "#yok"}]})
        self.assertEqual(kod, 1)
        self.assertIn("Liste: #yok sayfada yok", c)
        kod, c = kos(False, "--an", "2026-06-01T12:00", zaman={"donemli": [{"ad": "Liste", "kap": "#yok"}]})
        self.assertEqual(kod, 0, c)


if __name__ == "__main__":
    unittest.main()
