/*! ysfdurak.com ortak ölçüm ve geri bildirim · https://olcum.ysfdurak.com/olcum.js
 *
 * Ayarlar (script etiketinde): data-proje, data-ekran="otomatik", data-dugme="yok", data-konum="sol", data-dil="en", data-renk="#6352d7"
 * Yer tutucu: üst çubuktaki <span data-geri-bildirim-yer></span> (CSS ile 40×40) varsa düğme oraya girer, açılışta kayma olmaz.
 *
 * Kullanım (statik uygulama):
 *   <script src="https://olcum.ysfdurak.com/olcum.js" data-proje="duruş-adı" data-ekran="otomatik" defer></script>
 * Uygulama içinden:
 *   olcum.ekran("rapor")        // ekran değişti (süre ölçümü bu ekrana geçer)
 *   olcum.olay("analiz_basladi")// bir işlem yapıldı (içerik değil, yalnızca adı)
 *   olcum.ara("reba", 3)       // site içi arama: kelime ve sonuç sayısı (kelime ziyaretçiye bağlanmadan saklanır)
 *   olcum.geriBildirimAc()      // geri bildirim penceresini aç
 * Yüklenmeden önce yapılan çağrılar için: (window.olcumKuyruk ||= []).push(["olay", "ad"])
 *
 * Gizlilik:
 *   - Çerez yok. Ölçüm açıkken tarayıcıda rastgele bir kimlik (localStorage) durur; sunucu onu bir kez daha karıştırarak saklar.
 *     Ölçüm kapalıyken (DNT/GPC ya da ?olcum=kapat) kimlik hiç oluşturulmaz; kapatınca var olan kimlikler silinir.
 *     Bu durumda geri bildirim kimliksiz gider ve ziyaretle ilişkilendirilmez.
 *   - Girilen içerik, ad, e-posta, IP saklanmaz. Yalnızca ekran/işlem adları, aktif süre, cihaz türü, dil ve geldiği site.
 *   - Tarayıcıda "Do Not Track" ya da "Global Privacy Control" açıksa hiçbir olay gönderilmez (geri bildirim yine çalışır).
 *   - Adrese ?olcum=kapat eklenirse o tarayıcıda ölçüm kapanır (kendi denemelerin sayılmasın diye); ?olcum=ac açar.
 *     ysfdurak.com alanlarında tek sefer yeter: ayar üst alan adına çerezle yazılır, bütün alt alan adlarında geçerlidir.
 *     Kapatınca o tarayıcının geçmiş ziyaret kayıtları da silinir (her alan adında, kapalıyken ilk girişte).
 *   - Otomatik tarayıcılar (Claude'un testleri, Playwright/Puppeteer/Selenium, başsız Chrome, Claude masaüstü uygulamasının
 *     tarayıcısı, arama botları) ölçülmez: navigator.webdriver ya da tarayıcı kimliğiyle tanınır. Sunucu da aynı kuralı uygular.
 */
(function () {
  'use strict';
  if (window.olcum && window.olcum.surum) return;

  var betik = document.currentScript;
  var veri = function (ad) { return (betik && betik.getAttribute('data-' + ad)) || (window.olcumAyar && window.olcumAyar[ad]) || ''; };
  var PROJE = veri('proje');
  var ADRES = veri('adres') || (betik && betik.src ? new URL(betik.src).origin : 'https://olcum.ysfdurak.com');
  var DUGME = veri('dugme') !== 'yok';
  var KONUM = veri('konum') === 'sol' ? 'sol' : 'sag';
  var OTOMATIK = veri('ekran') === 'otomatik';
  // Düğme ve ana renk uygulamanın rengine uysun diye (ör. data-renk="#6352d7"); yalnızca #rrggbb kabul edilir.
  var RENK = /^#[0-9a-f]{6}$/i.test(veri('renk')) ? veri('renk') : '#24423a';
  if (!PROJE) return console.warn('[olcum] data-proje eksik');

  var dil = function () {
    var d = veri('dil') || document.documentElement.lang || navigator.language || 'tr';
    return /^en/i.test(d) ? 'en' : 'tr';
  };
  var METIN = {
    tr: { dugme: 'Geri bildirim ver', baslik: 'Uygulama hakkında ne düşünüyorsunuz?', puan: 'Puanınız', ipucu: 'Neyi beğendiniz, neyi eksik ya da kafa karıştırıcı buldunuz?',
      donus: 'Bana dönüş yapabilirsiniz', eposta: 'E-posta adresiniz', gonder: 'Gönder', kapat: 'Kapat', tesekkur: 'Teşekkürler! Geri bildiriminiz bana ulaştı.',
      not: 'Anonimdir. E-postanız yalnızca kutuyu işaretlerseniz saklanır.', hata: 'Gönderilemedi. Biraz sonra tekrar deneyin.', yildiz: ' yıldız' },
    en: { dugme: 'Give feedback', baslik: 'What do you think of this app?', puan: 'Your rating', ipucu: 'What did you like? What was missing or confusing?',
      donus: 'You may contact me', eposta: 'Your email address', gonder: 'Send', kapat: 'Close', tesekkur: 'Thank you! Your feedback has reached me.',
      not: 'Anonymous. Your email is stored only if you tick the box.', hata: 'Could not send. Please try again shortly.', yildiz: ' star' },
  };

  // --- Ölçüm izni ---
  var depo = function (tur) { try { return window[tur]; } catch (e) { return null; } };
  var yerel = depo('localStorage'), oturumDepo = depo('sessionStorage');
  var oku = function (d, k) { try { return d && d.getItem(k); } catch (e) { return null; } };
  // Ortak kapatma: ysfdurak.com'un herhangi bir adresinde ?olcum=kapat bir kez açılınca bütün alt alan adlarında
  // (ivme., diyalog., emanet. ...) ölçüm kapanır. localStorage her alan adına ayrı olduğu için üst alan adına çerez yazılır.
  // Çerez yalnız "1" taşır; sunucuya kimlik ya da başka bilgi götürmez (Pusula aynı çerezi sunucuda okur).
  var ustAlan = /(^|\.)ysfdurak\.com$/.test(location.hostname) ? '; domain=ysfdurak.com' : '';
  var ortakKapali = function () { try { return /(?:^|;\s*)olcum_kapali=1(?:;|$)/.test(document.cookie); } catch (e) { return false; } };
  var ortakKapat = function (k) {
    try { document.cookie = 'olcum_kapali=' + (k ? '1; max-age=157680000' : '; max-age=0') + '; path=/' + ustAlan + '; SameSite=Lax' + (location.protocol === 'https:' ? '; Secure' : ''); } catch (e) { /* çerez kapalı */ }
  };
  var yaz = function (d, k, v) { try { d && (v == null ? d.removeItem(k) : d.setItem(k, v)); } catch (e) {} };
  // Kapatınca bu tarayıcının geçmiş ziyaret kayıtları da sunucudan silinir (kendi denemelerin istatistikte kalmasın).
  // Kimlik her alan adında ayrı durduğu için silme, o alan adına ölçüm kapalıyken ilk girişte yapılır.
  var unutGitti = false;
  function kimlikleriSil() {
    var z = oku(yerel, 'olcum_z');
    if (z && !unutGitti) {
      unutGitti = true;
      try {
        fetch(ADRES + '/v1/unut', { method: 'POST', body: JSON.stringify({ p: PROJE, z: z }), headers: { 'Content-Type': 'text/plain' }, keepalive: true, credentials: 'omit' })
          .then(function (r) { if (r.ok) yaz(yerel, 'olcum_z', null); }).catch(function () {});
      } catch (e) {}
    }
    yaz(oturumDepo, 'olcum_o', null); yaz(oturumDepo, 'olcum_sh', null);
  }
  try {
    var q = new URLSearchParams(location.search).get('olcum');
    if (q === 'kapat') { yaz(yerel, 'olcum_kapali', '1'); ortakKapat(true); kimlikleriSil(); }
    if (q === 'ac') { yaz(yerel, 'olcum_kapali', null); ortakKapat(false); }
  } catch (e) {}
  // Kalıcılık (olcum.js 7, 9 Aralık 2026):
  //  - Göç: 30 Kasım 2026'dan önce ?olcum=kapat yalnız o alt alan adının localStorage'ına yazılıyordu; ortak çerez yoksa
  //    bu tarayıcı diğer projelerde sayılmaya devam ediyordu. Eski bayrak görülünce ortak çerez de yazılır.
  //  - Tazeleme: Chrome çerez ömrünü 400 günle sınırlar (5 yıl yazsak da). Kapalı tarayıcıda her ziyarette çerez tazelenir.
  var kendiKapali = function () { return oku(yerel, 'olcum_kapali') === '1' || ortakKapali(); };
  try { if (kendiKapali()) { ortakKapat(true); kimlikleriSil(); } } catch (e) {}
  // Otomatik ziyaret: sunucudaki OTOMASYON kalıbıyla aynı (src/uygulama.js). Bu ziyaretlerde kimlik oluşmaz, olay gitmez.
  // src/uygulama.js'teki OTOMASYON ile BİREBİR aynı (test/olcum.test.js denetler).
  var OTOMASYON = /HeadlessChrome|Playwright|Puppeteer|Selenium|PhantomJS|Claude|Anthropic|Lighthouse|bot\b|crawler|spider|python-requests|curl\/|wget|node-fetch|undici|Go-http-client|axios|Google-|GoogleOther|Mediapartners-Google|APIs-Google|FeedFetcher|BingPreview|facebookexternalhit|meta-externalagent|ChatGPT-User|Perplexity-User|MistralAI-User|PTST\/|GTmetrix|Pingdom|Site24x7|StatusCake/i;
  var otomatik = (function () {
    try { return navigator.webdriver === true || OTOMASYON.test(navigator.userAgent || ''); } catch (e) { return false; }
  })();
  var izin = function () {
    return !otomatik && oku(yerel, 'olcum_kapali') !== '1' && !ortakKapali() && navigator.globalPrivacyControl !== true && navigator.doNotTrack !== '1' && window.doNotTrack !== '1';
  };
  // Ölçüm kapalıyken bu alan adında eski kimlik kaldıysa (kapatma başka alan adında yapıldı): geçmişi sil.
  if (!izin() && oku(yerel, 'olcum_z')) kimlikleriSil();

  // --- Kimlikler: ziyaretçi (kalıcı, rastgele) ve oturum (sekme, 30 dk hareketsizlikte yenilenir) ---
  var rastgele = function () {
    if (window.crypto && crypto.randomUUID) return crypto.randomUUID();
    var a = new Uint8Array(16); crypto.getRandomValues(a);
    return Array.prototype.map.call(a, function (b) { return ('0' + b.toString(16)).slice(-2); }).join('');
  };
  // Kimlikler yalnız ölçüm izni varken ve ilk gerektiğinde oluşturulur; izin yoksa tarayıcıya hiçbir şey yazılmaz.
  var ziyaretci = null, oturum = null, yeniOturum = false;
  var sonHareket = Date.now();
  function kimlik() {
    if (!izin()) return false;
    if (ziyaretci) return true;
    ziyaretci = oku(yerel, 'olcum_z') || rastgele();
    yaz(yerel, 'olcum_z', ziyaretci);
    oturum = oku(oturumDepo, 'olcum_o');
    var onceki = Number(oku(oturumDepo, 'olcum_sh')) || 0;
    yeniOturum = !oturum || Date.now() - onceki > 30 * 60e3;
    if (yeniOturum) { oturum = rastgele(); yaz(oturumDepo, 'olcum_o', oturum); }
    yaz(oturumDepo, 'olcum_sh', String(sonHareket));
    return true;
  }

  // --- Kuyruk ve gönderim ---
  var kuyruk = [];
  var temiz = function (s) { return String(s == null ? '' : s).toLowerCase().replace(/[^a-z0-9_:-]/g, '_').slice(0, 48); };
  var paket = function (olaylar) {
    return JSON.stringify({ p: PROJE, z: ziyaretci, o: oturum, d: dil(), c: matchMedia('(max-width: 760px)').matches ? 'mobil' : 'masaustu', k: kaynak(), e: olaylar });
  };
  function kaynak() {
    try {
      var u = new URLSearchParams(location.search).get('utm_source');
      if (u) return temiz(u);
      // Telefona/bilgisayara kurulmuş uygulama (PWA) penceresi: kaynak "pwa", panelde kurulu kullanım ayrıca görünür.
      if ((window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true) return 'pwa';
      if (!document.referrer) return '';
      var h = new URL(document.referrer).hostname.replace(/^www\./, '');
      return h === location.hostname ? '' : h;
    } catch (e) { return ''; }
  }
  function ekle(o) {
    if (!kimlik()) return;
    kuyruk.push(o);
    if (kuyruk.length >= 40) gonder(false);
  }
  function gonder(cikis) {
    if (!kimlik()) return void (kuyruk.length = 0);
    // Sayfayı açıp hiç kaydırmadan, dokunmadan, tuşa basmadan çıkan ziyaret (çoğunlukla tarayıcı kimliğiyle gelen bot)
    // sayılmaz: ilk gerçek etkileşime kadar olaylar bekletilir; etkileşim olmadan sayfa kapanırsa kuyruk sayfayla birlikte yok olur.
    // Kuyruk burada SİLİNMEZ (olcum.js 14, 24 Aralık 2026): "gizlendi" sayfanın kapandığı anlamına gelmez. Dokunmadan başka
    // sekmeye geçip dönen kişinin açılış ve ekran kaydı siliniyor, yalnız süresi yazılıyordu ("2 kişi, 1 görüntülenme").
    if (!insan) return;
    while (kuyruk.length) {
      var govde = paket(kuyruk.splice(0, 50));
      // text/plain: tarayıcı ön kontrol (preflight) isteği atmaz; sunucu yine Origin'e bakar.
      if (cikis && navigator.sendBeacon && navigator.sendBeacon(ADRES + '/v1/olay', new Blob([govde], { type: 'text/plain' }))) continue;
      try { fetch(ADRES + '/v1/olay', { method: 'POST', body: govde, headers: { 'Content-Type': 'text/plain' }, keepalive: true, credentials: 'omit' })
        .then(function (r) { if (r.status >= 502 && r.status <= 504) geriKoy(govde); }, function () { geriKoy(govde); }); } catch (e) {}
    }
  }
  // Sunucuya ulaşamayan paket (ağ kopması, servis güncellenirken 502) sonraki gönderimde yeniden denenir; en çok 200 olay bekler.
  function geriKoy(govde) {
    if (!kimlik()) return;
    kuyruk = JSON.parse(govde).e.concat(kuyruk).slice(0, 200);
  }

  // --- Aktif süre: sekme görünürken ve kişi son 60 sn içinde etkileşimdeyken sayılır ---
  var ekranAdi = null, birikim = 0, sonTik = Date.now();
  var insan = false, imlec = null;
  var etkilesim = function (e) {
    // Arkada ya da yanda açık duran pencerenin üstünden geçen fare kullanım değildir (olcum.js 15, 30 Aralık 2026): tarayıcı
    // odakta olmayan pencereye de mousemove yollar, açık unutulan kurulu uygulama saatlerce "kullanılıyor" görünüyordu.
    // Tıklama, kaydırma, dokunma ve tuş odaktan bağımsız sayılır.
    // Sayfa duran imlecin altında açılınca ya da çizilince tarayıcı kendisi de mousemove üretir (olcum.js 16): hiç dokunmayan
    // ziyaret ara sıra kişi sayılıyordu. İmlecin yeri değişmedikçe sayılmaz; ilk olay yalnız yeri öğretir.
    if (e && e.type === 'mousemove') {
      if (!e.clientX && !e.clientY) return;  // yeri henüz bilinmeyen imleç 0,0 gelir
      var yer = e.screenX + ',' + e.screenY, ayni = imlec === null || imlec === yer;
      imlec = yer;
      if (ayni || !document.hasFocus()) return;
    }
    sonHareket = Date.now();
    if (ziyaretci && izin()) yaz(oturumDepo, 'olcum_sh', String(sonHareket));
    // Yalnız güvenilir (kullanıcının ürettiği) olay ilk etkileşim sayılır; ilk etkileşimde bekleyen olaylar gönderilir.
    if (e && e.isTrusted && !insan) { insan = true; if (oturum && izin()) yaz(oturumDepo, 'olcum_o', oturum); setTimeout(function () { gonder(false); }, 0); }
  };
  ['pointerdown', 'keydown', 'scroll', 'touchstart', 'mousemove', 'wheel'].forEach(function (t) { addEventListener(t, etkilesim, { passive: true, capture: true }); });
  etkilesim();
  // Görünürlük olaydan önceki hâliyle tutulur: "gizlendi" olayı geldiğinde visibilityState çoktan 'hidden' olduğu için son
  // tikten beri geçen süre (5 sn'ye kadar) sayılmıyor, çok kısa ziyaret 0 sn görünüyordu (olcum.js 14).
  var gorunur = document.visibilityState === 'visible';
  function tik() {
    var simdi = Date.now();
    if (gorunur && simdi - sonHareket < 60e3) birikim += Math.min(simdi - sonTik, 15e3);
    sonTik = simdi;
  }
  function sureyiYaz() {
    tik();
    if (ekranAdi && birikim >= 1000) ekle({ a: 'sure', s: ekranAdi, t: birikim });
    birikim = 0;
  }
  setInterval(tik, 5e3);
  setInterval(function () { sureyiYaz(); gonder(false); }, 20e3);
  document.addEventListener('visibilitychange', function () {
    if (document.visibilityState === 'hidden') { sureyiYaz(); gorunur = false; gonder(true); } else { gorunur = true; sonTik = Date.now(); }
  });
  addEventListener('pagehide', function () {
    sureyiYaz(); gonder(true);
    // Hiç etkileşim olmadan kapanan sayfa oturumu başlatmış sayılmaz: yoksa aynı sekmedeki sonraki sayfa "oturum sürüyor"
    // sanır ve oturum:basla hiç gönderilmez.
    if (!insan && yeniOturum) yaz(oturumDepo, 'olcum_o', null);
  });

  function ekran(ad) {
    ad = temiz(ad);
    if (!ad || ad === ekranAdi) return;
    sureyiYaz();
    ekranAdi = ad;
    ekle({ a: 'ekran', s: ad });
    // Ekran değişince kısa bir gecikmeyle gönder: sekme aniden kapanırsa çok az veri kaybolsun.
    clearTimeout(ekranZamanlayici);
    ekranZamanlayici = setTimeout(function () { gonder(false); }, 2000);
  }
  var ekranZamanlayici;
  function olay(ad) {
    ad = temiz(ad);
    if (ad) ekle({ a: ad, s: ekranAdi });
  }
  // Site içi arama: aranan kelime ve sonuç sayısı. Sunucu kelimeyi ziyaretçiden ayrı tabloya yazar (kimin aradığı tutulmaz);
  // e-posta, adres ya da telefon gibi görünen metinleri hiç kaydetmez.
  function ara(terim, sonuc) {
    terim = String(terim == null ? '' : terim).replace(/\s+/g, ' ').trim().slice(0, 60);
    if (terim.length < 2) return;
    ekle({ a: 'ara', s: ekranAdi, m: terim, n: Math.max(0, Math.min(9999, Number(sonuc) || 0)) });
  }

  // --- Tarayıcı hataları (Aralık 2026): kullanıcının ekranında patlayan JavaScript hatası sessiz kalmasın ---
  // Yalnız bu sitenin ve olcum.js'in dosyalarındaki hatalar sayılır; eklentiler ve başka sitelerin betikleri ("Script error.")
  // atılır. Ağ kopması ve ResizeObserver uyarısı gibi kullanıcının elinde olmayan gürültü de atılır. İleti kısaltılır,
  // tırnak içindeki metin sunucuda kod adına benzemiyorsa silinir. Bir sayfadan en çok 5 farklı hata gider.
  var hataGorulen = {}, hataAdet = 0;
  var GURULTU = /Failed to fetch|NetworkError|Load failed|AbortError|ResizeObserver loop|Script error/i;
  function bizim(dosya) {
    try { var o = new URL(dosya, location.href).origin; return o === location.origin || o === new URL(ADRES).origin; } catch (e) { return false; }
  }
  function yerAl(dosya, satir, sutun) {
    return dosya ? String(dosya).split(/[?#]/)[0].split('/').pop().slice(0, 60) + (satir ? ':' + satir + (sutun ? ':' + sutun : '') : '') : '';
  }
  function hataBildir(ileti, yer) {
    ileti = String(ileti || '').replace(/\s+/g, ' ').slice(0, 300);
    if (!ileti || GURULTU.test(ileti) || hataAdet >= 5 || hataGorulen[ileti + '|' + yer]) return;
    hataGorulen[ileti + '|' + yer] = 1;
    hataAdet++;
    ekle({ a: 'hata', s: ekranAdi, m: ileti, f: yer });
  }
  addEventListener('error', function (e) {
    // Yakalama değil kabarcık evresi: resim/betik yükleme hataları pencereye ulaşmaz, yalnız çalışan kod hataları gelir.
    if (e && e.message && e.filename && bizim(e.filename)) hataBildir(e.message, yerAl(e.filename, e.lineno, e.colno));
  });
  addEventListener('unhandledrejection', function (e) {
    var r = e && e.reason;
    var cerceve = r && r.stack && String(r.stack).match(/((?:https?:)?\/\/[^\s)]+?):(\d+):(\d+)/);
    if (!cerceve || !bizim(cerceve[1])) return;
    hataBildir((r.name || 'Error') + ': ' + (r.message || ''), yerAl(cerceve[1], cerceve[2], cerceve[3]));
  });

  // --- Geri bildirim penceresi (Shadow DOM: uygulamanın stilleriyle çakışmaz) ---
  var kok, golge, pencere, sonOdak, dkok;
  var CSS = ':host{all:initial;--renk:' + RENK + '}*{box-sizing:border-box;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}' +
    '.dugme{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:40px;border-radius:999px;font-size:14px;font-weight:600;cursor:pointer;white-space:nowrap}' +
    '.cubuk,.simge{background:transparent;color:inherit;border:1px solid currentColor;padding:4px 13px;min-height:34px}.simge{width:40px;height:40px;padding:0}' +
    '.baglanti{background:none;color:inherit;border:0;padding:0;min-height:24px;font-weight:400;text-decoration:underline}.baglanti .ikon{display:none}' +
    '.son{background:transparent;color:inherit;border:1px solid currentColor;padding:8px 16px;margin:12px 16px calc(16px + var(--altbosluk,0px))}' +
    '.kose{position:fixed;bottom:calc(16px + var(--altbosluk,0px));z-index:2147483000;border:0;background:var(--renk);color:#fff;padding:10px 16px;box-shadow:0 4px 14px rgba(0,0,0,.18)}' +
    '@media(max-width:599px){.kose{width:48px;height:48px;padding:0}.kose .metin{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}' +
    '.sag{right:16px}.sol{left:16px}.ikon{width:20px;height:20px;flex:none}' +
    '.simge .metin{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}' +
    '.dugme:focus-visible,button:focus-visible,textarea:focus-visible,input:focus-visible{outline:3px solid #7cc39b;outline-offset:2px}' +
    '.perde{position:fixed;inset:0;z-index:2147483001;background:rgba(15,20,18,.45);display:flex;align-items:flex-end;justify-content:center;padding:16px}' +
    '@media(min-width:600px){.perde{align-items:center}}.kutu{background:#fff;color:#1f2d27;width:100%;max-width:420px;border-radius:14px;padding:20px;box-shadow:0 12px 40px rgba(0,0,0,.25)}' +
    'h2{margin:0 0 12px;font-size:17px}label{display:block;font-size:13px;color:#4d5c55;margin:12px 0 6px}.yildizlar{display:flex;gap:4px}' +
    '.yildizlar button{border:0;background:none;font-size:28px;line-height:1;color:#6b756f;cursor:pointer;padding:2px}.yildizlar button.dolu{color:#8a5a00}' +
    '.puanyaz{font-size:14px;font-weight:600;margin-left:8px;min-width:2.5em;color:#1f2d27}.puansatir{display:flex;align-items:center}' +
    'textarea,input[type=email]{width:100%;border:1px solid #cfd6d1;border-radius:8px;padding:9px 10px;font-size:14px;color:inherit;background:#fff}textarea{min-height:96px;resize:vertical}' +
    '.satir{display:flex;align-items:center;gap:8px;margin-top:10px;font-size:13px}.satir label{margin:0;color:inherit}.not{font-size:12px;color:#66746d;margin-top:10px}' +
    '.alt{display:flex;justify-content:flex-end;gap:8px;margin-top:16px}.alt button{border-radius:8px;padding:9px 14px;font-size:14px;cursor:pointer;border:1px solid #cfd6d1;background:#fff;color:#1f2d27}' +
    '.alt .ana{background:var(--renk);color:#fff;border-color:var(--renk)}.alt .ana:disabled{opacity:.6}.hata{color:#b3261e;font-size:13px;margin-top:8px}' +
    '@media(prefers-color-scheme:dark){.yildizlar button{color:#8c9a92}.yildizlar button.dolu{color:#f2c14e}.puanyaz{color:#e4ebe6}.kutu{background:#1d2420;color:#e4ebe6}label,.not{color:#a3b0a8}textarea,input[type=email],.alt button{background:#151a17;color:#e4ebe6;border-color:#36413a}.alt .ana{background:#7cc39b;color:#10201a;border-color:#7cc39b}}';

  function hazirla() {
    if (kok) return;
    kok = document.createElement('div');
    kok.setAttribute('data-olcum', '');
    golge = kok.attachShadow({ mode: 'open' });
    // Stil: mümkünse oluşturulmuş stil sayfası (adoptedStyleSheets). Bu yol sayfanın CSP'sinde 'unsafe-inline'
    // gerektirmez; sıkı politikalı uygulamalar (ör. Diyalog) gevşetmeden kullanabilir. Desteklemeyen tarayıcıda <style>.
    if ('adoptedStyleSheets' in golge && typeof CSSStyleSheet === 'function' && 'replaceSync' in CSSStyleSheet.prototype) {
      var sayfa = new CSSStyleSheet(); sayfa.replaceSync(CSS); golge.adoptedStyleSheets = [sayfa];
    } else {
      var stil = document.createElement('style');
      stil.textContent = CSS;
      golge.appendChild(stil);
    }
    if (DUGME) {
      var d = document.createElement('button');
      d.className = 'dugme';
      d.type = 'button';
      d.setAttribute('aria-label', METIN[dil()].dugme);
      d.innerHTML = '<svg class="ikon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
        '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg><span class="metin"></span>';
      // Uygulama dili sonradan değiştirirse (ör. ?lang=en betik yüklendikten sonra <html lang> yazılır) düğme de değişir.
      var etiketle = function () {
        d.setAttribute('aria-label', METIN[dil()].dugme);
        d.querySelector('.metin').textContent = METIN[dil()].dugme;
      };
      etiketle();
      if (window.MutationObserver && !veri('dil'))
        new MutationObserver(etiketle).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
      d.addEventListener('click', function () { ac(); });
      dkok = document.createElement('span');
      dkok.setAttribute('data-olcum-dugme', '');
      var dg = dkok.attachShadow({ mode: 'open' }), dcss = CSS.replace(':host{all:initial;', ':host([hidden]){display:none!important}:host{all:initial;display:inline-flex;flex:none;color:inherit;position:relative;margin-inline-start:6px;vertical-align:middle;').replace('*{box-sizing', ':host([data-yer=son]){display:flex;justify-content:center;margin:0}:host([data-yer=yuva]){margin:0}*{box-sizing');
      if ('adoptedStyleSheets' in dg && typeof CSSStyleSheet === 'function' && 'replaceSync' in CSSStyleSheet.prototype) {
        var ds = new CSSStyleSheet(); ds.replaceSync(dcss); dg.adoptedStyleSheets = [ds];
      } else { var de = document.createElement('style'); de.textContent = dcss; dg.appendChild(de); }
      dg.appendChild(d);
    }
    document.body.appendChild(kok);
    if (DUGME) {
      // Yer tutucu (<span data-geri-bildirim-yer>, geri-bildirim.js ile aynı ad): düğme ölçüm beklemeden simge olarak oraya
      // girer, açılışta hiçbir öğe kaymaz (20 Aralık 2026). Yoksa sayfa açıldıktan sonra yer aranır.
      var yuva = document.querySelector('[data-geri-bildirim-yer]'), dd = dkok.shadowRoot.querySelector('.dugme');
      if (yuva) { yuva.appendChild(dkok); dkok.setAttribute('data-yer', 'yuva'); dd.className = 'dugme simge'; }
      yerBul(dkok, dd);   // yer tutucu sonradan çizilir ya da yeniden çizilirse düğmeyi oraya taşır
    }
  }

  // Yer (Aralık 2026): düğme içeriğin üstünde yüzmez. Önce üst çubukta son düğmenin yanına girer; çubuğu taşırıyor ya da
  // ikinci satıra itiyorsa yalnız simge olur, yine sığmazsa sayfanın sonuna (altbilgi) iner. Hiçbiri olmazsa (kaydırılmayan tam
  // ekran uygulama) eski köşe yerine döner. Pencere ayrı kutudadır: çubuğun içinde kalıp kırpılmaz.
  function yerBul(kutu, dugme) {
    var bekleyen = 0, oncekiEn = 0, oncekiImza = '';
    // Çubuktaki düğme sayısı değişince (giriş yapıldı, dil düğmesi sonradan geldi) yer yeniden aranır.
    function imza() { return cubuklar().map(function (h) { return h.querySelectorAll('a,button,select').length; }).join(); }
    function gorunur(e) { var r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; }
    function bicim(b) { kutu.setAttribute('data-yer', b); dugme.className = 'dugme ' + (b === 'yuva' ? 'simge' : b) + (b === 'kose' ? ' ' + KONUM : ''); }
    // Ekran genişliği belgenin kendisinden okunur: telefonda sayfa taşınca window.innerWidth de taşan genişliğe büyür,
    // "scrollWidth - innerWidth" hep 0 çıkar ve altbilgiye giren düğme sayfayı genişletir (Kıvılcım, 19 Aralık 2026: 390 → 436 px).
    function en() { return document.documentElement.clientWidth || window.innerWidth; }
    function tasiyor() { return document.documentElement.scrollWidth - en(); }
    function cubuklar() {
      return Array.prototype.filter.call(document.querySelectorAll('header,[role="banner"],nav'), function (h) {
        if (!gorunur(h) || (h.tagName === 'NAV' && (h.closest('header') || anaMenude(h.querySelector('a,button') || h))) || h.closest('dialog,[role="dialog"],main article,section')) return false;
        var r = h.getBoundingClientRect(), ust = getComputedStyle(h).position === 'fixed' || getComputedStyle(h).position === 'sticky' ? r.top : r.top + window.scrollY;
        return ust < 60 && r.height < 130 && r.width > en() * 0.5;
      });
    }
    // Ana gezinme menüsünün içine girilmez; üç dört bağlantılık köşe grubu (dil, kaynak kod) menü sayılmaz.
    function anaMenude(e) { var n = e.closest('nav'); return !!n && n.querySelectorAll('a,button').length > 4; }
    // Yana kayan menüde ekran dışında kalan sekme de ölçü verir; gerçekten görünene bakılır.
    function ortulu(e, h) {
      var r = e.getBoundingClientRect(), u = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
      return r.top >= 0 && r.bottom <= window.innerHeight && h.contains(u) && u !== e && !e.contains(u) && !u.contains(e);
    }
    function sagi(e) { var n = e.closest('nav'), s = e.getBoundingClientRect().right; return n ? Math.min(s, n.getBoundingClientRect().right) : s; }
    function dene(h) {
      var boy = h.getBoundingClientRect().height, tasma = tasiyor(), hr = h.getBoundingClientRect();
      var ogeler = Array.prototype.filter.call(h.querySelectorAll('a,button,select'), function (e) { return gorunur(e) && !kutu.contains(e) && !ortulu(e, h); });
      if (!ogeler.length) return false;
      // En üst satırdaki en sağ öğe
      var ilk = Math.min.apply(null, ogeler.map(function (e) { return e.getBoundingClientRect().top; }));
      var son = ogeler.filter(function (e) { return e.getBoundingClientRect().top < ilk + 24; })
        .sort(function (a, b) { return sagi(b) - sagi(a); })[0];
      // Önce son öğenin yanı; orası bölünmez bir grupsa (TR | EN) ya da yer yoksa bir üst kutunun yanı denenir.
      var menu = son.closest('[role="tablist"],ul') || (anaMenude(son) ? son.closest('nav') : null);
      if (menu && menu !== h && h.contains(menu)) son = menu;
      for (var kat = 0, cipa = son; kat < 4 && cipa !== h && cipa.parentElement; kat++, cipa = cipa.parentElement) {
        if (kutu.parentNode) kutu.parentNode.removeChild(kutu);   // kendi genişliğimiz ölçüye karışmasın
        var ust = cipa.parentElement, dr = cipa.getBoundingClientRect();
        if (ust.tagName === 'LABEL' || dr.width > en() * 0.8) continue;
        ust.insertBefore(kutu, cipa.nextSibling);
        var bicimler = cipa.tagName === 'A' && getComputedStyle(cipa).borderTopWidth === '0px' ? ['baglanti'] : en() >= 900 ? ['cubuk', 'simge'] : ['simge'];
        for (var i = 0; i < bicimler.length; i++) {
          bicim(bicimler[i]);
          var r = dugme.getBoundingClientRect(), s = cipa.getBoundingClientRect();
          if (h.getBoundingClientRect().height <= boy + 8 && tasiyor() <= tasma && r.width > 0 && r.right <= Math.min(en(), hr.right) + 1 &&
            r.left >= s.right - 1 && Math.abs(r.top + r.height / 2 - (s.top + s.height / 2)) < 6 && Math.abs(s.width - dr.width) < 3 && Math.abs(s.height - dr.height) < 3) return true;
        }
      }
      return false;
    }
    function yerlestir() {
      bekleyen = 0;
      // Yer tutucu sonradan da gelebilir ya da yeniden çizilebilir (giriş sonrası çizilen çubuk, kabuğu baştan yazan
      // uygulama: Destek Merkezi, Aday, 20 Aralık 2026): her seferinde önce ona bakılır.
      var yuva = document.querySelector('[data-geri-bildirim-yer]');
      if (yuva) {
        if (kutu.parentNode !== yuva) yuva.appendChild(kutu);
        if (kutu.getAttribute('data-yer') !== 'yuva') bicim('yuva');
        return;
      }
      var b = kutu.getAttribute('data-yer');
      if (kutu.isConnected && b && b !== 'kose' && en() === oncekiEn && imza() === oncekiImza && gorunur(dugme) && (b !== 'son' || !cubuklar().some(function (h) { return !h.hasAttribute('data-gb-denendi'); }))) return;
      if (en() !== oncekiEn || imza() !== oncekiImza) Array.prototype.forEach.call(document.querySelectorAll('[data-gb-denendi]'), function (h) { h.removeAttribute('data-gb-denendi'); });
      oncekiEn = en();
      oncekiImza = imza();
      var h = cubuklar();
      for (var i = 0; i < h.length; i++) {
        if (dene(h[i])) return;
        h[i].setAttribute('data-gb-denendi', '');
      }
      if (kutu.parentNode) kutu.parentNode.removeChild(kutu);
      var kayar = document.documentElement.scrollHeight > window.innerHeight + 2;
      document.body.appendChild(kutu);
      var alt = Array.prototype.filter.call(document.querySelectorAll('footer'), function (f) { return gorunur(f) && !f.closest('dialog,[role="dialog"],article,aside'); }).pop();
      var tasma = tasiyor();
      bicim('son');
      if (alt) { alt.appendChild(kutu); if (tasiyor() > tasma) document.body.appendChild(kutu); }
      // Alta sabitlenmiş menü varsa düğme onun altında kalmasın: kutunun altına menü boyu kadar boşluk eklenir.
      var boy = window.innerHeight, bosluk = 0;
      document.elementsFromPoint(window.innerWidth / 2, boy - 4).forEach(function (e) {
        for (; e && e !== document.body && e !== document.documentElement; e = e.parentElement)
          if (getComputedStyle(e).position === 'fixed') { var r = e.getBoundingClientRect(); if (r.height <= boy / 3) bosluk = Math.max(bosluk, boy - r.top); return; }
      });
      kutu.style.setProperty('--altbosluk', Math.round(bosluk) + 'px');
      var g = getComputedStyle(document.body), k = getComputedStyle(document.documentElement);
      if (!gorunur(dugme) || ((g.overflowY === 'hidden' || k.overflowY === 'hidden' || !kayar) && dugme.getBoundingClientRect().bottom > boy)) { document.body.appendChild(kutu); bicim('kose'); }
    }
    function iste() { if (!bekleyen) bekleyen = setTimeout(yerlestir, 500); }
    // Sunucuda çizilen sayfalarda çatı (React) sayfayı devralmadan araya öğe girmemeli: açılış bitene kadar beklenir.
    function basla() {
      setTimeout(function () {
        yerlestir();
        window.addEventListener('resize', iste);
        try { new MutationObserver(iste).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['class', 'hidden', 'style'] }); } catch (e) { /* eski tarayıcı */ }
      }, 600);
    }
    if (document.readyState === 'complete') basla(); else window.addEventListener('load', basla);
  }

  function ac(ekranArg) {
    hazirla();
    if (pencere) return;
    var m = METIN[dil()];
    var puan = null;
    sonOdak = document.activeElement;
    pencere = document.createElement('div');
    pencere.className = 'perde';
    pencere.innerHTML =
      '<div class="kutu" role="dialog" aria-modal="true" aria-labelledby="ob"><h2 id="ob"></h2>' +
      '<label id="op"></label><div class="puansatir"><div class="yildizlar" role="radiogroup" aria-labelledby="op"></div><span class="puanyaz" aria-hidden="true"></span></div>' +
      '<label for="om"></label><textarea id="om" maxlength="2000"></textarea>' +
      '<div class="satir"><input type="checkbox" id="od"><label for="od"></label></div>' +
      '<div class="eposta" hidden><label for="oe"></label><input type="email" id="oe" maxlength="200" autocomplete="email"></div>' +
      '<p class="not"></p><p class="hata" role="alert" hidden></p>' +
      '<div class="alt"><button type="button" class="vazgec"></button><button type="button" class="ana"></button></div></div>';
    var $ = function (s) { return pencere.querySelector(s); };
    $('#ob').textContent = m.baslik;
    $('#op').textContent = m.puan;
    $('label[for=om]').textContent = m.ipucu;
    $('label[for=od]').textContent = m.donus;
    $('label[for=oe]').textContent = m.eposta;
    $('.not').textContent = m.not;
    $('.vazgec').textContent = m.kapat;
    $('.ana').textContent = m.gonder;
    // Puan: tek seçimli radyo grubu (ekran okuyucu "3 yıldız, seçili, 3/5" der). Seçim yalnız renkle değil,
    // dolu/boş yıldız biçimi ve yanında yazan "3/5" ile de görünür; renkler beyaz/koyu zeminde en az 3:1.
    var yildizlar = $('.yildizlar'), puanYaz = $('.puanyaz');
    var sec = function (n, odakla) {
      puan = n;
      Array.prototype.forEach.call(yildizlar.children, function (c, j) {
        c.textContent = j < n ? '\u2605' : '\u2606';
        c.classList.toggle('dolu', j < n);
        c.setAttribute('aria-checked', String(j + 1 === n));
        c.tabIndex = j + 1 === n ? 0 : -1;
      });
      puanYaz.textContent = n + '/5';
      if (odakla) yildizlar.children[n - 1].focus();
    };
    for (var i = 1; i <= 5; i++) (function (n) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = '\u2606';
      b.setAttribute('role', 'radio');
      b.setAttribute('aria-label', n + m.yildiz + ' (' + n + '/5)');
      b.setAttribute('aria-checked', 'false');
      b.tabIndex = n === 1 ? 0 : -1;
      b.addEventListener('click', function () { sec(n); });
      b.addEventListener('keydown', function (e) {
        var k = e.key, h = null;
        if (k === 'ArrowRight' || k === 'ArrowUp') h = Math.min(5, (puan || 0) + 1);
        else if (k === 'ArrowLeft' || k === 'ArrowDown') h = Math.max(1, (puan || 2) - 1);
        else if (k === 'Home') h = 1; else if (k === 'End') h = 5;
        else if (k === ' ' || k === 'Enter') { e.preventDefault(); sec(n); return; }
        if (h) { e.preventDefault(); sec(h, true); }
      });
      yildizlar.appendChild(b);
    })(i);
    $('#od').addEventListener('change', function (e) { $('.eposta').hidden = !e.target.checked; });
    $('.vazgec').addEventListener('click', kapat);
    pencere.addEventListener('click', function (e) { if (e.target === pencere) kapat(); });
    pencere.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') kapat();
      if (e.key === 'Tab') {
        var odak = pencere.querySelectorAll('button,textarea,input:not([hidden])');
        var gorunur = Array.prototype.filter.call(odak, function (x) { return x.offsetParent !== null; });
        var ilk = gorunur[0], son = gorunur[gorunur.length - 1];
        if (e.shiftKey && golge.activeElement === ilk) { son.focus(); e.preventDefault(); }
        else if (!e.shiftKey && golge.activeElement === son) { ilk.focus(); e.preventDefault(); }
      }
    });
    $('.ana').addEventListener('click', function () {
      var hata = $('.hata');
      var metin = $('#om').value.trim();
      var eposta = $('#od').checked ? $('#oe').value.trim() : '';
      if (!metin && !puan) { hata.textContent = dil() === 'en' ? 'Give a rating or write a few words.' : 'Bir puan verin ya da birkaç kelime yazın.'; hata.hidden = false; return; }
      this.disabled = true;
      var dugme = this;
      fetch(ADRES + '/v1/geri-bildirim', {
        method: 'POST', credentials: 'omit', headers: { 'Content-Type': 'text/plain' },
        // Ölçüm kapalıysa kimlik gönderilmez (boş): geri bildirim ziyaretle ilişkilendirilmez.
        body: JSON.stringify({ p: PROJE, z: kimlik() ? ziyaretci : '', o: kimlik() ? oturum : '', d: dil(), s: temiz(ekranArg || ekranAdi || ''), r: puan, m: metin, i: eposta }),
      }).then(function (r) { return r.json().then(function (b) { if (!r.ok) throw Error(b.hata || m.hata); }); })
        .then(function () {
          pencere.querySelector('.kutu').innerHTML = '<h2></h2><div class="alt"><button type="button" class="ana"></button></div>';
          $('h2').textContent = m.tesekkur;
          $('.ana').textContent = m.kapat;
          $('.ana').addEventListener('click', kapat);
          $('.ana').focus();
        })
        .catch(function (e) { hata.textContent = e.message || m.hata; hata.hidden = false; dugme.disabled = false; });
    });
    golge.appendChild(pencere);
    setTimeout(function () { var y = yildizlar.firstChild; y && y.focus(); }, 0);
  }
  function kapat() {
    if (!pencere) return;
    pencere.remove();
    pencere = null;
    if (sonOdak && sonOdak.focus) try { sonOdak.focus(); } catch (e) {}
  }

  // --- Otomatik ekran (statik, çok sayfalı ya da # ile gezilen uygulamalar) ---
  if (OTOMATIK) {
    var yolAdi = function () { return temiz((location.pathname.replace(/\/+$/, '').split('/').pop() || 'ana') + (location.hash ? '_' + location.hash.slice(1) : '')); };
    var izle = function () { ekran(yolAdi()); };
    ['pushState', 'replaceState'].forEach(function (f) {
      var asil = history[f];
      history[f] = function () { var r = asil.apply(this, arguments); setTimeout(izle, 0); return r; };
    });
    addEventListener('popstate', izle);
    addEventListener('hashchange', izle);
    izle();
  }

  if (kimlik() && yeniOturum) ekle({ a: 'oturum:basla' });

  // --- İndirmeye giden tıklama (olcum.js 11, 19 Aralık 2026) ---
  // GitHub'ın indirme sayacı bizim doğrulama indirmelerimizi ve botları da sayar; ziyaretçinin gerçekten indirmeye
  // gittiğini bu olay gösterir: "indir:<depo>". Sayılan bağlantılar: github.com/ysfdurak/<depo>/releases… (sürüm
  // sayfası ya da dosya) ve sayfanın kendi indirme bağlantıları (download niteliği ya da kurulum dosyası uzantısı:
  // hedef bu projenin adı). Bağlantıya dokunulmaz, yalnız ad gider (dosya adı gitmez).
  var KURULUM_UZANTI = /\.(exe|msi|zip|vsix|xlsm|xlam|apk|dmg|appimage|tar\.gz)$/i;
  function indirmeHedefi(a) {
    try {
      var u = new URL(a.getAttribute('href'), location.href);
      if (u.protocol !== 'https:' && u.protocol !== 'http:') return null;
      var h = u.hostname.replace(/^www\./, '');
      var p = u.pathname.split('/');
      if (h === 'github.com') return p[1] === 'ysfdurak' && p[2] && p[3] === 'releases' ? p[2] : null;
      if (h === 'objects.githubusercontent.com' || h === 'release-assets.githubusercontent.com') return null;
      if (a.hasAttribute('download') || KURULUM_UZANTI.test(u.pathname)) return PROJE;
    } catch (e) {}
    return null;
  }
  function indirmeTikla(e) {
    if (e.type === 'auxclick' && e.button !== 1) return;
    var a = e.target && e.target.closest && e.target.closest('a[href]');
    var hedef = a && indirmeHedefi(a);
    if (!hedef) return;
    if (e.isTrusted) insan = true;  // gerçek tıklama etkileşimdir (pointerdown'dan önce gelebilen klavye Enter'ı da)
    olay('indir:' + hedef);
    gonder(true);  // sayfa GitHub'a geçerken kuyruk kaybolmasın
  }
  document.addEventListener('click', indirmeTikla, true);
  document.addEventListener('auxclick', indirmeTikla, true);

  // --- Uygulamayı cihazına kuran kişi (olcum.js 16, 30 Aralık 2026) ---
  // Kurulu uygulamanın açılışı "pwa" kaynağıyla görünüyordu, kurulum anı görünmüyordu. Chrome ve Edge kurulum bitince
  // "appinstalled" üretir; Safari (iPhone, Mac) ve Firefox üretmez, oradaki kurulum yalnız sonraki açılışla görünür.
  var kuruldu = false;
  addEventListener('appinstalled', function (e) {
    if (kuruldu) return;
    kuruldu = true;
    if (e.isTrusted) insan = true;  // kurulumu kişi onaylar: gerçek etkileşimdir
    olay('pwa:kuruldu');
    gonder(true);  // kurulum biter bitmez sekme uygulama penceresine taşınabilir
  });

  window.olcum = {
    surum: 16,
    // Gizlilik sayfasındaki anahtar için: 'kapali' (kendi ayarı), 'dnt' (DNT/GPC), 'otomatik' (test/bot), 'acik'.
    durum: function () {
      if (kendiKapali()) return 'kapali';
      if (otomatik) return 'otomatik';
      if (navigator.globalPrivacyControl === true || navigator.doNotTrack === '1' || window.doNotTrack === '1') return 'dnt';
      return 'acik';
    },
    ekran: ekran,
    olay: olay,
    ara: ara,
    geriBildirimAc: function (e) { ac(e); },
    kapat: function () { yaz(yerel, 'olcum_kapali', '1'); ortakKapat(true); kuyruk.length = 0; kimlikleriSil(); ziyaretci = oturum = null; },
    ac: function () { yaz(yerel, 'olcum_kapali', null); ortakKapat(false); },
  };
  var bekleyen = window.olcumKuyruk || [];
  window.olcumKuyruk = { push: function (c) { var f = window.olcum[c[0]]; f && f.apply(null, c.slice(1)); } };
  bekleyen.forEach(function (c) { window.olcumKuyruk.push(c); });

  // --- Ölçüm sağlığı testi (olcum.js 10, 18 Aralık 2026) ---
  // Günlük iş akışı (ysfdurak.com → .github/workflows/olcum-saglik.yml) sayfayı ?olcum=sentetik&c=<çalışma no> ile açar.
  // Bu sayfa "olcum.js yüklendi, proje adı doğru, sunucuya ulaşılıyor" kanıtını ayrı uca gönderir. Ölçüm akışına
  // (kimlik, olay, sayım) hiç dokunmaz: kimlik oluşmaz, olay tablosuna yazılmaz. Sunucu, iş akışının anahtarla açmadığı
  // çalışma numarasını kabul etmez; bu adresi elle açan birinin kaydı atılır.
  try {
    var sq = new URLSearchParams(location.search);
    if (sq.get('olcum') === 'sentetik' && /^[a-f0-9]{32}$/.test(sq.get('c') || '')) {
      setTimeout(function () {
        try {
          fetch(ADRES + '/v1/sentetik', { method: 'POST', body: JSON.stringify({ p: PROJE, c: sq.get('c'), s: ekranAdi || '', v: String(window.olcum.surum) }), headers: { 'Content-Type': 'text/plain' }, keepalive: true, credentials: 'omit' }).catch(function () {});
        } catch (e) {}
      }, 1500);
    }
  } catch (e) {}

  if (document.body) hazirla(); else document.addEventListener('DOMContentLoaded', hazirla);
  setTimeout(function () { gonder(false); }, 3000);
})();
