"""Hoyrat testinin sınavı: bilerek bozulmuş sayfada her hata türünü bulmalı, düzgün sayfada susmalı. Playwright Chromium ister."""
import contextlib
import io
import json
import signal
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))
import hoyrat

SAYFA = """<!doctype html><meta name=viewport content="width=device-width"><style>%(stil)s</style><main><h1>Deneme sayfası burada</h1>
<textarea id=m></textarea><button id=k type=button>Kaydet</button><input type=file id=f multiple><button id=y type=button>Yükle</button><p id=s></p><div id=l></div><p id=o style="overflow:hidden"></p></main><script>
const s = document.getElementById("s"), l = document.getElementById("l"), bozuk = %(bozuk)s; let mesgul = false;
k.onclick = async () => { if (!bozuk && mesgul) return; mesgul = true; if (bozuk && m.value.includes("🏴")) throw new Error("emoji okunamadı"); if (!m.value.trim()) { mesgul = false; s.textContent = "Metin gerekli"; return }
  try { const r = await fetch("kayit", {method: "POST", body: m.value}); const v = await r.json();
    if (r.ok) { const d = document.createElement("div"); bozuk ? d.innerHTML = m.value : d.textContent = m.value; l.append(d); o.textContent = "Son kayıt: " + m.value; s.textContent = "Kaydedildi " + v.id } else if (!bozuk) s.textContent = "Reddedildi: en çok 5.000 harf"; } catch (e) { if (bozuk) throw e; s.textContent = "Bağlantı yok" } mesgul = false };
y.onclick = async () => { const d = [...f.files]; let n = 0; if (!d.length) { s.textContent = "Dosya seç"; return }
  for (const x of d.slice(0, 3)) { const r = await fetch("foto", {method: "POST", headers: {"content-type": "image/jpeg"}, body: x}); if (r.ok) n++ }
  s.textContent = bozuk ? "Tamam" : n + " yüklendi, " + (d.length - n) + " alınmadı: en çok 3 görsel" };
</script>"""


class Sunucu(BaseHTTPRequestHandler):
    bozuk, no, sayfa = True, 0, None

    def log_message(self, *a):
        pass

    def yaz(self, durum, govde, tur="application/json"):
        self.send_response(durum)
        self.send_header("content-type", tur + "; charset=utf-8")
        self.send_header("content-length", str(len(govde)))
        self.end_headers()
        self.wfile.write(govde)

    def do_GET(self):
        if self.sayfa:
            return self.yaz(200, self.sayfa.encode(), "text/html")
        stil = "" if self.bozuk else "* { overflow-wrap: anywhere; max-width: 100% }"
        self.yaz(200, (SAYFA % {"stil": stil, "bozuk": json.dumps(self.bozuk)}).encode(), "text/html")

    def do_POST(self):
        veri = self.rfile.read(int(self.headers["content-length"]))
        if self.path == "/foto":
            return self.yaz(201 if self.bozuk or (veri[:2] == b"\xff\xd8" and len(veri) < 3_000_000) else 400, b'{"id": 1}')
        if b"DROP" in veri and self.bozuk:
            return self.yaz(500, b"{}")
        if len(veri) > 5000:
            return self.yaz(400, b"{}")
        Sunucu.no += 1
        self.yaz(201, json.dumps({"id": Sunucu.no}).encode())


def kos(bozuk, duzen=None, sayfa=None, *ek):
    Sunucu.bozuk, Sunucu.sayfa = bozuk, sayfa
    h = ThreadingHTTPServer(("127.0.0.1", 0), Sunucu)
    threading.Thread(target=h.serve_forever, daemon=True).start()
    with tempfile.NamedTemporaryFile("w", suffix=".json") as f:
        json.dump({"diller": {"tr": ""}, "bekle_ms": 100, "duzen": duzen or [{"ad": "form"}]}, f)
        f.flush()
        cikti = io.StringIO()
        with mock.patch.object(sys, "argv", ["hoyrat.py", "--adres", f"http://127.0.0.1:{h.server_port}/", "--ayar", f.name, *ek]), contextlib.redirect_stdout(cikti):
            kod = hoyrat.main()
    h.shutdown()
    return kod, cikti.getvalue()


class HoyratTesti(unittest.TestCase):
    def test_kapali_alan_beklenmez(self):
        """29 Aralık 2026, Termin: fill() kapalı alanın açılmasını 4 sn bekliyordu; 13 kapalı alan her metinde 52 sn sürüyordu."""
        sayfa = "<!doctype html><main><h1>Kapalı alanlı deneme sayfası</h1><input id=a>" + "<input disabled><input readonly value=1>" * 4 + "<p id=s></p></main><script>a.oninput = () => s.textContent = a.value.slice(0, 5)</script>"
        bas = time.time()
        kod, cikti = kos(False, None, sayfa, "--yalniz", "yazi")
        self.assertEqual(kod, 0, cikti)
        self.assertLess(time.time() - bas, 40, "kapalı alanlar bekleniyor")

    def test_bozuk_sayfada_hepsini_bulur(self):
        kod, c = kos(True)
        self.assertEqual(kod, 1, c)
        for tur in ("yazılan HTML çalıştı", "sunucu hatası", "reddedildi ama söylenmedi", "yana taşma", "tek iş birden çok kayıt açtı",
                    "fazla dosya söylenmeden atıldı", "görsel olmayan dosya kabul edildi", "sayfa hatası", "uzun sözcük kutusunda kesildi"):
            self.assertIn(tur, c)

    def test_duzgun_sayfada_susar(self):
        kod, c = kos(False)
        self.assertEqual(kod, 0, c)

    def test_adresi_yanlis_ekran_temiz_sayilmaz(self):
        """Kesit Power BI, 22 Aralık 2026: beş ekranın adresi uygulamada yoktu, hep ana sayfa denetleniyordu."""
        sayfa = "<main><h1></h1><p>Uygulamanın içeriği burada görünür</p></main><script>const c = () => { document.querySelector('h1').textContent = {'#dersler': 'Dersler'}[location.hash] || 'Ana sayfa' }; c(); onhashchange = c</script>"
        kod, c = kos(False, ["", "#dersler", "#curr", "#paths"], sayfa, "--yalniz", "maymun", "--adet", "2")
        self.assertEqual(kod, 1, c)
        self.assertIn('ekran açılmadı · #paths: "#curr" ekranıyla aynı içerik', c)
        kod, c = kos(False, ["", "#dersler", "#ana"], sayfa, "--yalniz", "maymun", "--adet", "2")
        self.assertEqual(kod, 0, c)

    def test_main_ogesi_olmayan_sayfada_ve_pencerede_dugmeye_basar(self):
        """Kıyas ve Teşvik: <main> yoktu, seri bölümü hiçbir düğme bulamıyor, 0 bulgu yazıyordu."""
        govde = "<h1>Main öğesi olmayan sayfa</h1><button onclick='throw new Error(`arka`)'>Arka</button>"
        self.assertIn("sayfa hatası", kos(False, None, govde, "--yalniz", "seri")[1])
        pencere = govde + "<div role=dialog><button onclick='throw new Error(`pencere`)'>Kaydet</button></div>"
        c = kos(False, None, pencere, "--yalniz", "seri")[1]
        self.assertIn("pencere", c)
        self.assertNotIn("arka", c)

    def test_takilmaz(self):
        """22 Aralık 2026: Destek'te "Demodan çık" (istekten sonra sayfa değişir) testi 2 saat bekletti; Kesit Python'da aramayla kısalan
        listenin silinen her alanı 30 sn bekletti."""
        def dur(*_):
            raise AssertionError("hoyrat testi takıldı")
        signal.signal(signal.SIGALRM, dur)
        cikis = "<main><h1>Çıkış düğmesi olan sayfa</h1><button onclick='fetch(`kayit`, {method: `POST`, body: `x`}).then(() => location.reload())'>Çık</button></main>"
        liste = ("<main><h1>Aramayla kısalan liste</h1><input type=search oninput='if (this.value) document.querySelector(`ul`).innerHTML = ``'><ul>"
                 + "<li><input></li>" * 40 + "</ul></main>")
        for sayfa, bolum in ((cikis, "seri"), (liste, "yazi")):
            signal.alarm(75)
            try:
                kos(False, None, sayfa, "--yalniz", bolum)
            finally:
                signal.alarm(0)

    def test_cok_satirli_dugmeye_basar(self):
        """Kesit Power BI, 22 Aralık 2026: yazısı birden çok satır olan düğme bulunamıyor, 2 dk beklenip sessizce atlanıyordu."""
        sayfa = "<main><h1>Çok satırlı düğmesi olan sayfa</h1><button onclick='throw new Error(`coksatir`)'><b>1</b><div>Hiç bilmiyorum</div><small>Başla</small></button></main>"
        self.assertIn("coksatir", kos(False, None, sayfa, "--yalniz", "seri")[1])

    def test_yenilenen_sayfanin_govdesi_yokken_bulgu_yazmaz(self):
        """Emanet ve Bütçe, 29 Aralık 2026: dil düğmesi sayfayı yeniler; o an bakılınca document.body boştu, "ekran yanıt vermiyor" yazılıyordu."""
        sayfa, arac = mock.Mock(), mock.Mock()
        sayfa.evaluate.side_effect = lambda js, *_: None if "document.body &&" in js else self.fail(js)
        hoyrat.Hoyrat.saglam(arac, sayfa, "ekran", "maymun")
        arac.not_et.assert_not_called()
        sayfa.wait_for_load_state.assert_called_once()

    def test_kendiliginden_kayit_dugmenin_cift_kaydi_sayilmaz(self):
        """İvme Tanımlar, 29 Aralık 2026: test alanları doldurunca iki ayrı kendiliğinden kayıt gidiyor, basılan "Menüyü aç" suçlanıyordu."""
        sayfa = ("<main><h1>Kendiliğinden kaydeden ekran</h1><input id=a><input id=b><button>Menüyü aç</button></main><script>let t; for (const x of ['a', 'b'])"
                 "document.getElementById(x).addEventListener('input', () => setTimeout(() => fetch('kayit', {method: 'POST', body: x}), 500 + 200 * (x === 'b')))</script>")
        self.assertNotIn("birden çok kayıt", kos(True, None, sayfa, "--yalniz", "seri")[1])
        cift = "<main><h1>Çift kaydeden ekran</h1><button onclick='fetch(`kayit`, {method: `POST`, body: `x`})'>Kaydet</button></main>"
        self.assertIn("birden çok kayıt", kos(True, None, cift, "--yalniz", "seri")[1])

    def test_canli_adreste_kosmaz(self):
        with mock.patch.object(sys, "argv", ["hoyrat.py", "--adres", "https://kalkan.ysfdurak.com/", "--ayar", "yok.json"]), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(hoyrat.main(), 2)


if __name__ == "__main__":
    unittest.main()
