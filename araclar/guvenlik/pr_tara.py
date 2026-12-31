#!/usr/bin/env python3
"""Portföy kurallarını PR'da koşturur: PR'ın getirdiği YENİ orta/YÜKSEK bulgu birleştirmeyi durdurur.

Neden (24 Aralık 2026): hata defterinin 15 günlük dökümünde 1144 kaydın yalnız 40'ını CI yakaladı; "bütün projelere
uygulanır" diye işaretlenen kayıtların çoğunun koruması tek projede kaldı, aynı hata kardeş projede yeniden yazıldı.
Ortak kurallar (tara.py) haftada bir, birleştikten sonra koşuyordu. Bu betik aynı kuralları her projenin PR'ında,
yalnız PR'ın eklediği bulgular için koşturur: eski bulgular (taban) birleştirmeyi durdurmaz, haftalık taramada kalır.

Kullanım: python3 araclar/guvenlik/pr_tara.py <depo-klasörü> <taban-commit>
  Depo klasörünün adı deponun adı olmalı (istisnalar.json depo adıyla eşleşir). Taban, PR'ın hedef dalındaki commit'tir.
Çıkış: 0 yeni bulgu yok · 1 yeni orta/YÜKSEK bulgu · 2 taban hazırlanamadı (sonuç "temiz" sayılmaz).
Ortak iş akışı: .github/workflows/portfoy-kurallari.yml (projeler pull_request'te çağırır).
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tara  # noqa: E402

DURDURAN = ('YÜKSEK', 'orta')


def anahtar(bulgu):
    """Aynı bulgu tabanda ve PR'da aynı anahtarı alır; mesajdaki sayılar (ör. "en az 20 soru") değişse de."""
    sev, kural, mesaj, yer = bulgu
    return sev, kural, re.sub(r'\d+', '#', mesaj), yer


def yeni_bulgular(pr, taban):
    eski = {anahtar(b) for b in taban}
    # Bir haftadan uzun eski kalan şablon kopyası tabanda da vardır; yine de durdurur, yoksa kopya hiç güncellenmez (29 Aralık 2026).
    return [b for b in pr if b[0] in DURDURAN and (b[1] == 'kopya-gecikti' or anahtar(b) not in eski)]


def taban_tara(depo_klasoru, taban):
    """Taban commit'i aynı adlı geçici klasöre açar (istisnalar depo adıyla eşleşir) ve tarar."""
    ad = os.path.basename(os.path.abspath(depo_klasoru))
    gecici = tempfile.mkdtemp()
    hedef = os.path.join(gecici, ad)
    try:
        r = subprocess.run(['git', 'worktree', 'add', '--detach', hedef, taban], cwd=depo_klasoru, capture_output=True, text=True)
        if r.returncode:
            return None, r.stderr.strip()
        return tara.tara(hedef)[1], ''
    finally:
        subprocess.run(['git', 'worktree', 'remove', '--force', hedef], cwd=depo_klasoru, capture_output=True)
        shutil.rmtree(gecici, ignore_errors=True)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    klasor, taban = sys.argv[1], sys.argv[2]
    depo, pr = tara.tara(klasor)
    eski, hata = taban_tara(klasor, taban)
    if eski is None:
        print(f'Taban ({taban}) açılamadı: {hata}. Depoyu fetch-depth: 0 ile al.')
        sys.exit(2)
    yeni = yeni_bulgular(pr, eski)
    print(f'# Portföy kuralları: {depo}\n')
    print(f'Kurallar: ysfdurak.com `araclar/guvenlik/tara.py` (gerekçeler `docs/GUVENLIK_TEMELI.md`, hata defteri). '
          f'Tabanda {len(eski)} bulgu, PR\'da {len(pr)}; yeni orta/YÜKSEK: {len(yeni)}.\n')
    for sev, kural, mesaj, yer in yeni:
        print(f'- [{sev}] `{kural}` {mesaj}' + (f' — `{yer}`' if yer else ''))
    if yeni:
        print('\nDüzelt ya da kural bu projede gerçekten geçerli değilse ysfdurak.com araclar/guvenlik/istisnalar.json\'a gerekçeyle ekle.')
    if tara.EKSIK:
        print('\nDenetim tamamlanamadı: ' + '; '.join(f'{y}: {n}' for _, y, n in tara.EKSIK))
    sys.exit(1 if yeni else 0)


if __name__ == '__main__':
    main()
