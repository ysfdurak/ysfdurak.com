"""Başlatma: python -m analiz   (ayarlar: .env.example)"""
import logging
import sys

import uvicorn

from . import kapi
from .app import olustur
from .config import yukle

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)  # her Arıza Defteri isteğini kayda yazmasın


def main() -> None:
    ayarlar = yukle()
    if ayarlar.hatalar:
        print("PROJE_ADI başlatılamadı, ayarları kontrol et:\n - " + "\n - ".join(ayarlar.hatalar), file=sys.stderr)
        sys.exit(1)
    import os
    port = int(os.environ.get("PORT", "8000"))
    logging.getLogger("servis").info("PROJE_ADI: %s · MCP %s", port, "açık" if ayarlar.mcp_acik else "kapalı")
    # Ters vekilin arkasında: X-Forwarded-For'u uvicorn değil gercek_ip yorumlar (proxy_headers kapalı).
    uvicorn.run(olustur(ayarlar), host=os.environ.get("HOST", "0.0.0.0"), port=port, proxy_headers=False,
                server_header=False, date_header=False, log_level="info", timeout_keep_alive=5,
                # Bağlantı sınırı yalnız emniyet; yoğunluk sınırı iş kapısında (kapi.py; Emanet, 23 Aralık 2026).
                limit_concurrency=kapi.baglanti_siniri(),
                # İstek başına günlük satırı yazılmaz (erişim kaydını vekil tutar). httptools ve uvloop requirements'ta:
                # uvicorn onları kendiliğinden kullanır. Emanet'te bu ikisi saf Python ayrıştırıcıyla birlikte istek başına
                # işlemcinin büyük payını tutuyordu; tek süreç komşu yükünde kuyruğa çöktü (31 Aralık 2026, emanet 1.3.4).
                access_log=False)


if __name__ == "__main__":
    main()
