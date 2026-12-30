<!-- bolum: Sunucu, yük ve yayın -->
### Gizli depolar ortak paket taramasının dışındaydı, düzeltme onlara ulaşmadı
**Etiket:** proje=ysfdurak.com · tarih=2026-12-30 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ysfdurak.com · `.github/workflows/guvenlik-taramasi.yml`, `araclar/guvenlik/depolar.txt`, `araclar/portfoy/envanter.json`
**Ne oldu:** Haftalık tarama "tam kapsam" derken gizli depolara bakmıyordu. Sorter Studio'da CSV paketi, Ünite Atölyesi'nde üç test kopyası eski kaldı. SQL Atölyesi envanterde hiç yoktu.
**Kök neden:** Tarama herkese açık adresle klonluyor; gizli depo süreli muafiyetle geçiliyordu. Muafiyet bütün kuralları kapsıyor, yerine neyin koştuğunu söylemiyordu. Hesap listesi de yalnız herkese açık depoları döndürüyor, yeni gizli depo görünmüyordu.
**Nasıl yakalandı:** Sorter Studio'daki eski kopyanın neden bildirilmediği araştırılırken.
**Düzeltme:** `araclar/portfoy/gizli_kopya.py`: gizli depolar salt okuma jetonuyla klonlanır, yalnız kopya ve paket kuralları koşar (rapor herkese açık olduğu için öteki güvenlik bulguları yazılmaz). SQL Atölyesi envantere girdi.
**Kural:** Muafiyet yazılırken yerine hangi denetimin koştuğu da yazılır. Bakılamayan depo "temiz" değil "tamamlanamadı" sayılır.
**Koruma:** Ortak: `araclar/portfoy/gizli_kopya.py` haftalık `guvenlik-taramasi.yml` içinde koşar; jeton yoksa ya da depo klonlanamazsa issue açık kalır. `araclar/portfoy/test_gizli_kopya.py`.
**Türdeş:** Sorter Studio, Ünite Atölyesi ve SQL Atölyesi yerelde tarandı; istatistik ve yapilacaklar kod taşımadığı için bakılmadı, ilk haftalık koşuda taranır. Ünite Atölyesi'ndeki üç eski test kopyası (`ekran_testleri.py`, `hoyrat.py`, `kor-cozucu.cjs`) açık.
**Anahtar:** gizli depo, muafiyet, kapsam, kopya-sapma, haftalık tarama, envanter, GIZLI_DEPO_TOKEN
