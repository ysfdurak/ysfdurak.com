"""Projeler kitabındaki soru kimlikleri kalıcıdır: aynı soru hep aynı kimliği taşır.

Neden (1 Ocak 2027): Ünite Atölyesi ilerlemeyi soru kimliğiyle saklar. Kimlikler sıra numarasıydı; araya kayıt ya da
konu girince numaralar kayıyordu. 23 Aralık ile 24 Aralık kitapları arasında aynı kimlik 2.007 soruda başka soruya düştü:
kitap yenilenseydi çözülmüş sayılan sorular değişecekti. Defter: docs/ogrenme/kitap/kimlik.json (soru anahtarı → kimlik);
satır silinmez, yalnız eklenir.

Denetim (CI): python3 tools/kitap_kimlik.py
"""
import hashlib, json, sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
DEFTER = KOK / "docs/ogrenme/kitap/kimlik.json"
KITAP = KOK / "docs/ogrenme/kitap/projeler.json"


def anahtarlar(kitap):
    """Her soru için (soru, anahtar): ünite + soru metni; aynı metin birden çoksa kaçıncısı olduğu."""
    sayac = {}
    for u in kitap["uniteler"]:
        for q in u["sorular"]:
            k = hashlib.sha1(f"{u['baslik']}\n{q['soru']}".encode()).hexdigest()[:12]
            sayac[k] = sayac.get(k, 0) + 1
            yield q, k if sayac[k] == 1 else f"{k}#{sayac[k]}"


def sabitle(kitap, defter):
    """Kitaptaki kimlikleri deftere göre yazar; yeni soruları deftere ekler. Eklenen sayısını döndürür."""
    dolu, yeni = set(defter.values()), 0
    for q, k in list(anahtarlar(kitap)):
        if k not in defter:
            defter[k] = q["id"] if q["id"] not in dolu else f"{q['id'].split('-')[0]}-{k}"
            assert defter[k] not in dolu, k
            dolu.add(defter[k])
            yeni += 1
        q["id"] = defter[k]
    return yeni


def defter_oku():
    return json.loads(DEFTER.read_text(encoding="utf-8")) if DEFTER.exists() else {}


def defter_yaz(d):
    DEFTER.write_text(json.dumps(d, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")


if __name__ == "__main__":
    d, kitap = defter_oku(), json.loads(KITAP.read_text(encoding="utf-8"))
    hata = []
    if len(set(d.values())) != len(d):
        hata.append("defterde aynı kimlik iki soruda")
    hata += [f"{q['id']}: defterde {d.get(k, 'yok')}" for q, k in anahtarlar(kitap) if d.get(k) != q["id"]]
    # Araya soru girince öbür kimlikler kaymamalı
    deneme = json.loads(json.dumps(kitap)); s = deneme["uniteler"][3]["sorular"]
    once = {q["soru"]: q["id"] for q in s}
    s.insert(5, dict(s[5], soru="Araya giren deneme sorusu"))
    for i, q in enumerate(s):
        q["id"] = f"kq-hata-defteri-{i}"
    sabitle(deneme, dict(d))
    if any(q["soru"] in once and q["id"] not in d.values() for q in s) or len({q["id"] for q in s}) != len(s):
        hata.append("araya soru girince kimlikler kaydı")
    if hata:
        sys.exit("Kitap kimlikleri kalıcı değil (tools/ogrenme-kitap.py ile üret):\n  " + "\n  ".join(hata[:10]))
    print(f"kitap kimlikleri: {len(list(anahtarlar(kitap)))} soru deftere uyuyor, defterde {len(d)} kimlik")
