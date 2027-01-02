# ysfdurak.com: Claude oturumları için

Bu depo portföy sitesinin yanında bütün projelerin ortak altyapısını taşır: güvenlik taraması (`araclar/guvenlik/`),
sunucu betikleri (`sunucu/`), öğrenme kitapçıkları ve hata defteri (`docs/ogrenme/kitapcik/`). Yanıtlar Türkçe.

## İşe başlarken
- Hata defteri iki yerde: yeni kayıtlar `docs/ogrenme/kitapcik/hata-defteri/` (her kayıt ayrı dosya), arşiv `docs/ogrenme/kitapcik/hata-defteri.md`.
  Proje adıyla ikisinde birden ara: `grep -rn -i "<proje>" docs/ogrenme/kitapcik/hata-defteri*`. Uyan kuralları işe baştan koy.
- Yeni hata düzeltilince deftere yaz: `python3 tools/hata-defteri-yeni.py "<bölüm>" "<başlık>" <proje> <uygulanir>` dosyayı açar. Arşive kayıt eklenmez.
  `hata-defteri.json`, `kitapcik-kalite.json` ve `docs/ALAN_HARITASI.md` üretilir ve depoda tutulmaz; eklemeye çalışma. Her kayıtta **Koruma** olur (test, betik, tarama kuralı ya da iş akışı);
  otomatikleşmiyorsa nedeni yazılır. `python3 tools/hata-defteri-kontrol.py` her PR'da bunu denetler.
  Etiketi `uygulanir=hepsi` olan kaydın koruması ortak olur: çoğunlukla `araclar/guvenlik/tara.py` kuralı (her projenin PR'ında
  `portfoy-kurallari.yml` ile koşar, yalnız PR'ın eklediği bulguda durur); ortak yapılamıyorsa Koruma'ya "ortak: yok: <neden>".
  **Türdeş** satırı açık iş bırakmaz (31 Aralık 2026'dan sonraki kayıtlar): "bakılmadı", "aranacak", "açık iş" yazan kayıt CI'da durur.
  Satır sayım gibidir: etiketteki `uygulanir`'e göre envanterdeki bütün depolar adıyla ve sonucuyla geçer, eksik kalan CI'da adıyla çıkar.
  Listeyi betik hazırlar: `python3 tools/hata-defteri-yeni.py "<bölüm>" "<başlık>" <proje> <uygulanir>`; her "?" yerine bakınca ne çıktığı yazılır.
  Aramayı da betik yapar: `python3 tools/turdes-ara.py <proje> <uygulanir> "<kalıp>"` depoları taze klonlar, `depo@commit: n dosya eşleşti` satırını ve açılacak dosyaları yazar (birebir aynı içerik bir kez);
  yanına sonuç eklenir. Commit numarası olmayan, iki depoda aynı olan ya da o depoda bulunmayan kanıt CI'da durur. Elle numara yazılmaz.

- **Sürüm düzeni (24 Aralık 2026):** Bulgu acil değilse kendi sürümünü açmaz; projenin tek taslak "Sıradaki sürüm" PR'ında birikir. Acil: yanlış sayı ya da sonuç, veri kaybı, güvenlik, yapılamayan iş. Ayrıntı ve yanlış veri riski olan projeler: `docs/YOL_HARITASI.md` → "Sürüm düzeni".

## Claude'un çalışma ortamı (hata defterinin aynı adlı bölümünden)
- **Açık işler listesi:** Liste bu depoda değil, gizli `ysfdurak/yapilacaklar` deposunda (26 Aralık 2026: açık depodayken sunucu adımları ve açık güvenlik işleri dışarıdan okunuyordu). Oturuma o depoyu da ekle (`add_repo`, yazma erişimiyle). Kullanıcının yapacağı işi, sunucu komutunu, hesap ya da fatura durumunu bu depodaki bir dosyaya, issue'ya ya da PR açıklamasına yazma; oraya yaz. Kullanıcıya bekleyen işleri aktarmadan önce dosyayı değil canlı issue'yu oku: `gh api "repos/ysfdurak/yapilacaklar/issues?labels=yapilacaklar&state=open" --jq '.[0].body'`. Dosyayı (`YAPILACAKLAR.md`, doğrudan main'e gönderilir) düzenlerken oradaki "kendiliğinden biten" maddeleri sil. Issue'nun başında "Bekleyen liste güncellemesi" varsa o PR'ların içeriğini de hesaba kat (birleşmemiş liste değişikliği). Bir sohbetten kalan işi "açık" diye söylemeden önce `git log origin/main --since=<o gün>`, ilgili klasör ve geçmiş sohbet araması ile doğrula (24 Aralık 2026: `ysf-guncelle` kurulmuşken "elle" denildi). Açık PR'lar işe göre gruplanır; kullanıcı grup adıyla onay verirse ("geri bildirim yer tutucusunu birleştir") gruptaki PR'ları sırayla `pr.sh birlestir` ile birleştir, kırmızı ya da çakışanı birleştirmeden bildir.
- **PR işleri:** `gh pr create` 403 verir (GraphQL kapalı). `bash araclar/claude/pr.sh ac <başlık> <açıklama-dosyası>`,
  `pr.sh guncelle` (sığ klonu derinleştirip main'i dala alır), `pr.sh hazir <no>` (taslaktan çıkarır; kullanıcı onayından sonra), `pr.sh birlestir <no>` (beklenen iş akışları bitip yeşil olmadan durur; gece yük testindeki projenin sunucu kodunu değiştiren PR'da o dalla koşmuş yeşil ortak yük testi ister, yoksa başlatma komutunu verir).
- **Uzun süren iş:** 20 dakikayı aşan ya da çıktısı 5 dakikadır değişmeyen iş beklenmez; son çıktısına bakılır, yerelde ayrıntılı koşulur, kök nedeni düzeltilir. `python3 araclar/portfoy/sure.py` bütün depoların iş sürelerini denetler (haftalık taramada da koşar).
- **Şablon değiştiyse:** aynı işte bütün projelere yay: `python3 araclar/portfoy/kopya_yay.py ../<depo>… --yaz` (davranışı değişen şablonda çağıran kodu da uyarla). Bir haftayı geçen kopya `kopya-gecikti` olur, projenin sonraki PR'ını durdurur.
- **Ana dalda kırmızı:** "Her şey temiz" yazmadan önce `node scripts/ana-dal-kirmizi.mjs` (bütün depolar, ~40 sn; sabah görevi her gün koşar). `is-izleme.mjs` ancak üst üste üç kırmızıda uyarır.
- **Paralel iş:** Her alt ajan kendi klasöründe: `git -C <depo> worktree add <scratchpad/klasör> -b <dal> origin/main`; ortak depo klasöründe dal değiştirme (21 Aralık 2026: commit'ler başka dala ve main'e düştü). `pr.sh ac`, yerel main origin'den ilerideyse durur.
- **Yayımlanan sürümü doğrulama:** Release dosyasını indirme (`gh api .../releases/assets/<id>`, tarayıcı, curl): her indirme organik sayaca yazılır. Kit iş akışının kopyasını indir: `gh run download <koşu> -R ysfdurak/<depo> -n surum-dosyalari`. Kopyası olmayan bir sürümü (kendi `surum.yml`'si olan depolar) yine de indirdiysen `araclar/istatistik/kendi-indirmeler.json`'a satır ekle. Kullanıcıya bağlantı verip bilgisayarına indirttiğin dosya da aynı: bağlantıyı verdiğin mesajla birlikte satırı yaz (26 Aralık 2026: yedi deneme indirmesi yazılmadı, "organik +8" göründü). Gece raporunun "Son kayıttan beri organik sayılan indirmeler" tablosu yazılmayanı dosya adıyla gösterir.
- **Excel:** Kullanıcının bilgisayarındaki Excel'e uzaktan metin yazma; pano güvenilir değil, iki kez komşu hücreler
  ezildi. Dosyayı `python3 araclar/windows/excel_hazirla.py <kaynak> <yazilacaklar.json> <çıktı>` ile burada hazırla,
  bilgisayara kopyala, dosya seçimini fareyle yap.
- **Önizleme:** Tıklamayı `araclar/onizleme/tikla.py` ile yap: Playwright tıklaması etkisizse sayfa içinden `el.click()` dener, sonucu sayfadan okur ve hangi yolun işlediğini söyler.
- **Tarayıcı aracında adsız düğme:** `read_page` iç öğelerden gelen adı göstermez; raporlamadan önce `outerHTML` ile doğrula. Gerçek adsız düğme ve canlı sayfada eksik açıklama/paylaşım etiketi her gün `araclar/gorsel/gorsel.py`'den gelir.
- **"İngilizcesi tamam" yazmadan önce:** iş iki dilde baştan sona yapılır (KONTROL_LISTESI 34): örnek veri, ayar dosyası, her sayfa/sekme, indirilen dosyanın her sayfası. Yalnız başlıklara bakılmaz.
- **"Eksik" diye öneri yazmadan önce:** site ya da proje için iyileştirme listesi kullanıcıya gitmeden depo oturuma eklenir; şablon, veri dosyaları ve `docs/kararlar.md` okunur, dosyalar komutla sayılır (26 Aralık 2026: başlık, yazar satırı ve PDF başlığı "yok" denildi, üçü de vardı). Alt alan adındaki uçlar için robots.txt önermeden önce yanıt başlığına bak: `X-Robots-Tag: noindex` varsa engel onu okunmaz kılar.
- **Search Console dizin sayısı:** tek günün sayısından sonuç yazma; satırın grafiğine bak ve listede olmayan birkaç adresi URL denetiminden geçir (26 Aralık 2026: Kesit için "21 dizin dışı" yazıldı, iki gün sonra 379 çıktı).
- **"Boş" ya da "yok" yazmadan önce:** sayfada açık boş durum metni görülmeli (geç yüklenen tablolar başlıkla gelir).
  Kitapçığa yazılacaksa ekran görüntüsüyle ve eski kayıtla karşılaştırarak.
- **PowerShell 5.1:** sayfa içeriği okunacaksa `Accept-Encoding: br` gönderme (Brotli açılamaz); "hiçbirinde yok"
  sonucunu bir örnekte başka yoldan doğrula.
- **Windows .cmd/.bat:** Türkçe harfli sabit yol yazma; `%~dp0`. Türkçe metin gerekiyorsa .ps1.
- **Sunucuda kaldırma:** `cd <klasör> && docker compose down` başka adla kurulmuş projede sessizce hiçbir şey yapmaz.
  `sudo bash sunucu/proje-kaldir.sh <NAME>` (ad `docker compose ls -a`'dan).

## Değişiklikten önce yerelde
```bash
python3 -m unittest araclar/bozma/test_bozma.py araclar/guvenlik/test_tara.py araclar/guvenlik/test_pr_tara.py araclar/guvenlik/test_eski_karar.py araclar/windows/test_excel_hazirla.py araclar/portfoy/test_kapsam.py araclar/portfoy/test_sure.py araclar/portfoy/test_kit_geride.py araclar/portfoy/test_kopya_yay.py araclar/portfoy/test_sayilar.py araclar/portfoy/test_taban.py araclar/portfoy/test_canli.py araclar/kurulum/test_statik_paket.py araclar/kurulum/test_is_akisi_kabuk.py araclar/kurulum/test_sunucu_kit.py araclar/i18n/test_i18n_kontrol.py araclar/i18n/test_i18n_py.py araclar/i18n/test_donustur_py.py sunucu/tetik/test_tetik.py sunucu/ilan-alarm/test_ilan_alarm.py sunucu/guncelle/test_guncelle.py sablonlar/kurum-paketi/yuk/ortak/test_ayar_kontrol.py sablonlar/kurum-paketi/yuk/ortak/test_kayit_denetim.py tools/test_kitapcik_iddia.py tools/test_hata_defteri.py tools/test_hata_defteri_canli.py araclar/istatistik/test_arsiv.py araclar/istemci/test_ozet.py sablonlar/ice-aktarma/test_ice_aktarma.py sablonlar/ortak-cati/test_ortak_cati.py sablonlar/sorgu-butcesi/test_sorgu_butcesi.py
node --test araclar/i18n/i18n.test.mjs tools/komut-notlari-kontrol.test.mjs scripts/is-izleme.test.mjs scripts/ana-dal-kirmizi.test.mjs scripts/yapilacaklar-kural.test.mjs scripts/portfoy-otomasyon-kural.test.mjs sablonlar/olcum-ders/uret.test.mjs sablonlar/ice-aktarma/ice-aktarma.test.mjs sablonlar/ortak-cati/ortak-cati.test.mjs sablonlar/kesit-cekirdek/kesit-cekirdek.test.mjs sablonlar/sorgu-butcesi/sorgu-butcesi.test.mjs && (cd araclar/i18n && npm ci) && node --test araclar/i18n/donustur.test.mjs && (cd araclar/mcp && npm ci) && node --test araclar/mcp/mcp-tur.test.mjs
bash sunucu/test/proje-kaldir.test.sh && bash araclar/claude/test_pr.sh && bash sunucu/test/nobetci-yedek.test.sh && bash sunucu/test/yedek-sqlite.test.sh && bash sunucu/test/istatistik.test.sh && bash sunucu/test/kurulum-olcum.test.sh
bash sunucu/test/geri-yukleme-provasi.test.sh   # gerçek PostgreSQL (/usr/lib/postgresql/*/bin) ister
python3 sunucu/olcum/test/tarayici_hata_test.py && python3 sunucu/olcum/test/tarayici_acilis_test.py && python3 sunucu/olcum/test/tarayici_indirme_test.py && python3 sunucu/olcum/test/tarayici_dil_test.py && python3 sunucu/olcum/test/tarayici_alt_cubuk_test.py && python3 araclar/gorsel/test_gorsel.py && python3 -m unittest araclar/i18n/test_gorunen_turkce.py araclar/onizleme/test_tikla.py sablonlar/ekran-testleri/test_duzen.py sablonlar/ekran-testleri/test_hoyrat.py sablonlar/ekran-testleri/test_iki_sekme.py sablonlar/ekran-testleri/test_turkce.py sablonlar/ekran-testleri/test_zaman_matrisi.py   # Playwright Chromium ister
(cd sunucu/olcum && npm ci && npm test)
node --test scripts/hesaplayicilar.test.mjs scripts/iddialar.test.mjs scripts/proje-iddialari.test.mjs scripts/proje-sayilari.test.mjs scripts/surumler.test.mjs && python3 -m unittest scripts/test_rehber_formlari.py scripts/test_risk_matrisi.py scripts/test_form_pdf.py   # form değiştiyse önce üretici (hepsi sonunda scripts/pdf_baglanti.py'yi çağırır: PDF'te rehber adresi tıklanır, yazar site adı): scripts/rehber_formlari_durus.py ../durus-ergonomi (ergonomi formlarının hepsi; Duruş'un formu değişince de), rehber_formlari.py (Fine-Kinney), rehber_formlari_etut.py (iş etüdü formları); rehberdeki vaka çizimi değiştiyse ardından en_ceviri.py (İngilizcesi)
python3 tools/hata-defteri-kontrol.py && python3 tools/kitapcik-iddia-kontrol.py && node tools/komut-notlari-kontrol.mjs
GH_CLI=1 python3 tools/hata-defteri-kontrol.py --canli --yerel /home/claude   # depolar arası: koruma CI'da koşuyor mu, düzeltme ana dalda mı (yeni aykırılık kırmızı)
python3 tools/ogrenme-kitapcik.py   # kitapçık .md değiştiyse soru bankalarını yeniden üret (CI güncel olmasını denetler)
python3 tools/hata-defteri-dizin.py   # hata defteri değiştiyse dizini yeniden üret (CI denetler)
python3 tools/alan-haritasi.py   # defter ya da on-test değiştiyse alan haritasını yeniden üret (CI denetler); --bos: boş hücreler
npm ci && npm run build && python3 scripts/test_sayfa_davranisi.py   # Playwright Chromium ister
```
