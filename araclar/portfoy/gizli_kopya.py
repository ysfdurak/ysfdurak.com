#!/usr/bin/env python3
"""Gizli depolarda eski ya da eksik ortak paket (30 Aralık 2026).

Ne oldu: haftalık tarama yalnız herkese açık depoları klonluyor, gizli depolar muaftı. Ortak CSV paketinin 27 Aralık'taki acil
düzeltmesi Sorter Studio'ya (gizli) ulaşmadı ve hiçbir tarama söylemedi; bozuk dosyada siparişler sessizce kayboluyordu.

Bu betik envanterde "gizli" olan depoları salt okuma jetonuyla klonlar ve tara.py'nin yalnız kopya ve paket kurallarını koşar.
Rapor herkese açık issue'ya yazıldığı için öteki güvenlik bulguları bilerek alınmaz; envantere girmemiş gizli deponun adı değil
sayısı yazılır.

Kullanım: GIZLI_DEPO_TOKEN=… python3 araclar/portfoy/gizli_kopya.py      (iş akışı: guvenlik-taramasi.yml)
          python3 araclar/portfoy/gizli_kopya.py --yerel /home/claude    (klonlar hazırsa; jeton istemez)
Jeton: yalnız okuma (Contents, Metadata), bütün depolar. Yoksa ya da bir depo klonlanamazsa sonuç "tamamlanamadı"dır.
Çıkış: 0 temiz · 1 eski ya da eksik paket, envanterde olmayan gizli depo · 2 tamamlanamadı.
"""
import base64
import json
import os
import subprocess
import sys
import tempfile
import urllib.request

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(KOK, 'araclar', 'guvenlik'))
import tara  # noqa: E402

KURALLAR = ('kopya-sapma', 'kopya-gecikti', 'csv-ortak-paket')


def gizli_depolar(envanter):
    return sorted(d for d, b in envanter.items() if 'gizli' in b.get('tur', []))


def bulgular(klasor):
    """Yalnız herkese açık rapora yazılabilecek kurallar: (önem, ileti, dosya)."""
    return [(s, m, y) for s, k, m, y in tara.tara(klasor, False)[1] if k in KURALLAR]


def rapor(sonuclar, eksik, envanter_disi=0):
    """sonuclar: {depo: bulgular}, eksik: klonlanamayanlar ya da nedenler → (metin, çıkış kodu)"""
    satir = ['## Gizli depolar: ortak paket kopyaları', '']
    for depo, B in sorted(sonuclar.items()):
        satir.append(f'- **{depo}**: ' + ('güncel' if not B else f'{len(B)} bulgu'))
        satir += [f'  - [{s}] {m}' + (f' — `{y}`' if y else '') for s, m, y in B]
    if envanter_disi:
        satir.append(f'- Envanterde olmayan {envanter_disi} gizli depo var: araclar/portfoy/envanter.json')
    satir += [f'- TAMAMLANAMADI: {n}' for n in eksik]
    return '\n'.join(satir) + '\n', 2 if eksik else 1 if envanter_disi or any(sonuclar.values()) else 0


def klonla(depo, hedef, jeton):
    # Jeton adrese ya da komut satırına yazılmaz: git ayarı ortam değişkeninden okunur, hata çıktısı basılmaz
    kimlik = base64.b64encode(f'x-access-token:{jeton}'.encode()).decode()
    ortam = {**os.environ, 'GIT_TERMINAL_PROMPT': '0', 'GIT_CONFIG_COUNT': '1', 'GIT_CONFIG_KEY_0': 'http.https://github.com/.extraheader',
             'GIT_CONFIG_VALUE_0': f'AUTHORIZATION: basic {kimlik}'}
    return subprocess.run(['git', 'clone', '-q', '--depth', '1', f'https://github.com/ysfdurak/{depo}.git', hedef], env=ortam, capture_output=True).returncode == 0


def hesaptaki_gizliler(jeton):
    adlar, sayfa = set(), 1
    while True:
        istek = urllib.request.Request(f'https://api.github.com/user/repos?visibility=private&affiliation=owner&per_page=100&page={sayfa}',
                                       headers={'Authorization': f'Bearer {jeton}', 'Accept': 'application/vnd.github+json'})
        liste = json.load(urllib.request.urlopen(istek, timeout=30))
        adlar |= {r['name'] for r in liste if not r['archived'] and not r['fork']}
        if len(liste) < 100:
            return adlar
        sayfa += 1


def main():
    with open(os.path.join(KOK, 'araclar', 'portfoy', 'envanter.json'), encoding='utf-8') as f:
        envanter = json.load(f)['depolar']
    depolar, sonuclar, eksik, disi = gizli_depolar(envanter), {}, [], 0
    yerel = sys.argv[sys.argv.index('--yerel') + 1] if '--yerel' in sys.argv else None
    jeton = os.environ.get('GIZLI_DEPO_TOKEN', '').strip()
    if yerel:
        for d in depolar:
            yol = os.path.join(yerel, d)
            if os.path.isdir(yol):
                sonuclar[d] = bulgular(yol)
            else:
                eksik.append(f'{d}: klasör yok')
    elif not jeton:
        eksik.append(f'GIZLI_DEPO_TOKEN tanımlı değil, {len(depolar)} gizli depo taranmadı')
    else:
        with tempfile.TemporaryDirectory() as g:
            for d in depolar:
                yol = os.path.join(g, d)
                if klonla(d, yol, jeton):
                    sonuclar[d] = bulgular(yol)
                else:
                    eksik.append(f'{d}: klonlanamadı (jetonun süresi ya da depo izni)')
        try:
            disi = len(hesaptaki_gizliler(jeton) - set(envanter))
        except Exception as h:
            eksik.append(f'hesaptaki gizli depolar listelenemedi ({type(h).__name__})')
    metin, kod = rapor(sonuclar, eksik, disi)
    print(metin)
    return kod


if __name__ == '__main__':
    sys.exit(main())
