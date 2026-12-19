"""İş akışlarındaki run: betikleri bash sözdizimi denetiminden (bash -n) geçmeli.

Neden: statik-kurulum-kiti.yml'de "${S:-DURUM.md'de ...}" içindeki kesme işareti bash'te
kapanmayan tırnak oldu; YAML geçerliydi, hata ancak üç projede sürüm çıkarken görüldü.
"""
import glob, os, re, subprocess, unittest
import yaml

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IFADE = re.compile(r"\$\{\{.*?\}\}", re.S)


def betikler(yol):
    with open(yol, encoding="utf-8") as f:
        veri = yaml.safe_load(f) or {}
    for is_adi, is_ in (veri.get("jobs") or {}).items():
        varsayilan = ((is_.get("defaults") or {}).get("run") or {}).get("shell", "bash")
        for i, adim in enumerate(is_.get("steps") or []):
            if "run" not in adim:
                continue
            kabuk = adim.get("shell", varsayilan)
            if not str(kabuk).startswith("bash"):
                continue
            yield f"{os.path.relpath(yol, KOK)} {is_adi} #{i} {adim.get('name', '')}", IFADE.sub("X", adim["run"])


def dosyalar():
    for desen in (".github/workflows/*.yml", "sablonlar/**/*.yml"):
        yield from glob.glob(os.path.join(KOK, desen), recursive=True)


class KabukSozdizimi(unittest.TestCase):
    def test_kesme_isareti_ornegi_yakalanir(self):
        sonuc = subprocess.run(["bash", "-n"], input="echo \"${S:-DURUM.md'de yok}\"\n", text=True, capture_output=True)
        self.assertNotEqual(sonuc.returncode, 0)

    def test_tum_run_betikleri(self):
        hatalar = []
        for yol in dosyalar():
            try:
                parcalar = list(betikler(yol))
            except (yaml.YAMLError, AttributeError):
                continue  # iş akışı olmayan yml
            for ad, metin in parcalar:
                s = subprocess.run(["bash", "-n"], input=metin, text=True, capture_output=True)
                if s.returncode:
                    hatalar.append(f"{ad}: {s.stderr.strip()}")
        self.assertEqual(hatalar, [], "\n".join(hatalar))


if __name__ == "__main__":
    unittest.main()
