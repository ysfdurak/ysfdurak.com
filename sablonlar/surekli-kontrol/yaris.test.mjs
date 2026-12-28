// Yarışın karar kuralları ve uçtan uca denemesi (yaris.mjs, yaris_isci.py, esitle.sh): node --test sablonlar/surekli-kontrol/yaris.test.mjs
import test from "node:test";
import assert from "node:assert/strict";
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { join } from "node:path";
import { tmpdir } from "node:os";
import { denetle, sinifla, yarisi, eskiKayitlar, setFarki, gerekceFarki, alanSayisi, duzenekFarki, alanAdi, ozet, hakemFarki, beklenenAzalan, bosBeklenen } from "./yaris.mjs";

const soru = (id, kume = "gundelik") => ({ id, kume, konu: "k", girdi: 1, beklenen: { genel: { a: 10, b: 2 } } });
const cevap = (a, b = 2, uyari = false) => ({ gorunum: { hesap: { genel: { a, b } } }, uyari });
const kos = (eski, yeni, bilinen, kume) => yarisi({ sorular: [soru("s1", kume)], eski: { s1: eski }, yeni: { s1: yeni }, bilinen });

test("doğruydu, yanlış oldu: kırmızı; gündelikte gerekçe de kurtarmaz", () => {
  assert.equal(kos(cevap(10), cevap(9)).kirmizi.length, 1);
  assert.equal(kos(cevap(10), cevap(9), { kabul: [{ soru: "s1", neden: "bilerek" }] }).kirmizi.length, 1);
  assert.equal(kos(cevap(10), cevap(9), { kabul: [{ soru: "s1", neden: "bilerek" }] }, "zor").kirmizi.length, 0);
  assert.equal(kos(cevap(10), cevap(9), { kabul: [{ soru: "s1", neden: " " }] }, "zor").kirmizi.length, 1);
});
test("iki sürümde yanlış alan, başka alandaki gerilemeyi gizlemez", () => {
  const r = kos(cevap(9), cevap(9, 3));
  assert.equal(r.satir[0].sinif, "yalnizEski");
  assert.equal(r.kirmizi[0].alan.alan, "hesap › genel › b");
});
test("ikisi de yanlış kırmızı değil; söyleyen yanlış sessizleşirse kırmızı", () => {
  assert.equal(kos(cevap(9), cevap(9)).kirmizi.length, 0);
  assert.equal(kos(cevap(9, 2, true), cevap(9), { acik: [{ soru: "s1", neden: "x" }] }).kirmizi.length, 1);
});
test("eksik alan, koşmayan soru ve kabul edilen bozuk girdi yanlış sayılır", () => {
  assert.equal(denetle({ genel: { a: 1 } }, { gorunum: { hesap: { genel: {} } } }).dogru, false);
  assert.equal(denetle({ genel: { a: 1 } }, undefined).dogru, false);
  assert.deepEqual([denetle({ hata: "red" }, { hata: "red" }).dogru, denetle({ hata: "red" }, { hata: "çöktü: x" }).dogru, denetle({ hata: "red" }, cevap(1)).sessiz], [true, false, true]);
  assert.equal(sinifla(denetle({ genel: { a: 1 } }, cevap(1)), denetle({ genel: { a: 1 } }, { hata: "çöktü: x" })).sinif, "yalnizEski");
});
test("bir görünümde kaybolan alan, başka görünümde durduğu için gizlenmez", () => {
  const iki = (x) => ({ gorunum: { hesap: { genel: { a: 10, b: 2 } }, paket: { genel: x } }, uyari: false });
  const r = kos(iki({ a: 10, b: 2 }), iki({ a: 10 }));
  assert.equal(r.kirmizi[0]?.alan.alan, "paket › genel › b");
});
test("eski kayıt: sessiz fark kırmızı, gerekçeli fark değil", () => {
  const kayitlar = [{ id: "v1/a", beklenen: { genel: { a: 1 } } }], c = { "v1/a": { gorunum: { paket: { genel: { a: 2 } } }, uyari: false } };
  assert.equal(eskiKayitlar({ kayitlar, cevap: c }).kirmizi.length, 1);
  assert.equal(eskiKayitlar({ kayitlar, cevap: c, bilinen: { eskiKayit: [{ kayit: "v1/a", neden: "düzeltme" }] } }).kirmizi.length, 0);
});
test("soru silmek ya da beklenen değiştirmek özette görünür; özet en çok 12 satır, yeşilde tek satır", () => {
  const a = soru("s1"), b = { ...soru("s2"), girdi: 2 }, fark = setFarki([a, b], [{ ...a, beklenen: { genel: { a: 11 } } }]);
  assert.deepEqual([fark.silinen, fark.beklenen], [["s2"], ["s1"]]);
  const yesil = kos(cevap(10), cevap(10)), sorular = Array.from({ length: 9 }, (_, i) => soru(`s${i}`, ["gundelik", "zor", "bozuk", "defterden"][i % 4]));
  const kirmizi = yarisi({ sorular, eski: Object.fromEntries(sorular.map((s) => [s.id, cevap(10)])), yeni: {} });
  assert.match(ozet({ yaris: yesil, duzenek: duzenekFarki({ fark }), sure: 1 }).metin, /KONTROLÜN KENDİSİ DEĞİŞTİ.*SİLİNEN SORU: 1.*BEKLENENİ DEĞİŞEN SORU: 1/);
  assert.equal(ozet({ yaris: yesil, sure: 1 }).metin.trim().split("\n").length, 1);
  const r = ozet({ yaris: kirmizi, duzenek: duzenekFarki({ fark }), sure: 1 });
  assert.ok(r.kirmizi && r.metin.trim().split("\n").length <= 12);
});
test("kontrolü gevşeten her değişiklik büyük yazılır; eski kayıt ya da karşılaştırılan alan azalırsa kırmızı", () => {
  const a = soru("s1"), b = { ...soru("s2"), girdi: 2 };
  const kaydi = setFarki([a, b], [{ ...b, id: "s1" }]);
  assert.deepEqual([kaydi.silinen, kaydi.girdi], [["s1"], []], "silinen sorudan sonra kayan kimlik karışmaz");
  const kume = setFarki([a], [{ ...a, id: "z1", kume: "zor" }]);
  assert.deepEqual([kume.kume, [...kume.gundelikti]], [["s1 → z1"], ["z1"]]);
  const z = { ...a, id: "z1", kume: "zor" }, bilinen = { kabul: [{ soru: "z1", neden: "bilerek" }] };
  assert.equal(yarisi({ sorular: [z], eski: { z1: cevap(10) }, yeni: { z1: cevap(9) }, bilinen, gundelikti: kume.gundelikti }).kirmizi.length, 1, "gündelikten taşınan soruda gerekçe geçmez");
  const alan = alanSayisi([a], { s1: { gorunum: { hesap: { genel: { a: 1, b: 2, c: 3 } }, excel: { genel: { a: 1 } } } } });
  assert.deepEqual(alan, { hesap: 2, excel: 1 });
  const d = duzenekFarki({ gerekce: gerekceFarki({ acik: [{ soru: "x" }] }, { acik: [{ soru: "x" }], ...bilinen }), tolerans: [{ goreli: 1e-7 }, { goreli: 0.05 }], eskiKayitSayisi: [96, 0], alan: [alan, { hesap: 2 }] });
  for (const x of ["GERİLEMESİ KABUL EDİLEN SORU: 1 (z1)", "KARŞILAŞTIRMA PAYI", "ESKİ KAYIT: 96 → 0", "KARŞILAŞTIRILAN ALAN, excel: 1 → 0"]) assert.ok(d.buyuk.join(" ").includes(x), x);
  assert.equal(d.kirmizi.length, 2);
  assert.equal(ozet({ yaris: kos(cevap(10), cevap(10)), duzenek: d, sure: 1 }).kirmizi, true);
});
test("taze sorularda listede olmayan sessiz yanlış kırmızıdır; alan adı kullanıcı diliyle yazılır", () => {
  const p = { sorular: [soru("s1")], eski: { s1: cevap(9) }, yeni: { s1: cevap(9) }, sessizKirmizi: true };
  assert.equal(yarisi(p).kirmizi.length, 1);
  assert.equal(yarisi({ ...p, yeni: { s1: cevap(9, 2, true) }, eski: { s1: cevap(9, 2, true) } }).kirmizi.length, 0);
  assert.equal(alanAdi("hesap › adim › Topla › katki", { hesap: "Ekran", adim: "", katki: "katkı (sn)" }), "Ekran: Topla, katkı (sn)");
  assert.equal(alanAdi("adim › Topla › katki", { adim: "", katki: "katkı (sn)" }), "Topla, katkı (sn)");
});
test("doğru sayısı bilinemeyen soru: uygulama uyarıyorsa yalnız sayısı yazılır, uyarmıyorsa taze koşuda kırmızı", () => {
  const s = { ...soru("s1", "zor"), bilinemez: "tekrar düzensiz" };
  const p = (uyari) => yarisi({ sorular: [s], eski: { s1: cevap(9, 2, uyari) }, yeni: { s1: cevap(9, 2, uyari) }, sessizKirmizi: true });
  const m = ozet({ yaris: p(true), sure: 1 });
  assert.equal(m.kirmizi, false);
  assert.match(m.metin, /1 soruda doğru sayı bilinemez/);
  assert.ok(!m.metin.includes("s1") && !m.metin.includes("Listede olmayan"));
  assert.equal(p(false).kirmizi.length, 1);
  assert.deepEqual(setFarki([soru("s1", "zor")], [s]).bilinemez, ["s1"], "soruyu bilinemez saymak özette görünür");
});

// ---- uçtan uca: küçük bir proje, iki dilde uyarlayıcı
const kur = (hesap) => {
  const k = mkdtempSync(join(tmpdir(), "sk-")), a = join(k, "tests/altin");
  mkdirSync(join(a, "eski-kayit"), { recursive: true });
  writeFileSync(join(k, "hesap.mjs"), `export const topla = (x) => ${hesap};\n`);
  writeFileSync(join(k, "hesap.py"), `def topla(x):\n    return ${hesap.replace("x.reduce((a, b) => a + b, 0)", "sum(x)").replace("x.length", "len(x)")}\n`);
  writeFileSync(join(a, "uyarlayici.mjs"), `import { join } from "node:path"; import { pathToFileURL } from "node:url";
export const yukle = (kok) => import(pathToFileURL(join(kok, "hesap.mjs")).href);
export const kostur = (v, s) => ({ gorunum: { ekran: { toplam: v.topla(s.girdi) } } });
export const eskiKayit = (v, k) => ({ gorunum: { ekran: { toplam: v.topla(k.veri) } } });\n`);
  writeFileSync(join(a, "uyarlayici.py"), `import sys, importlib
def yukle(kok):
    sys.path.insert(0, kok)
    return importlib.import_module("hesap")
def kostur(v, s):
    return {"gorunum": {"ekran": {"toplam": v.topla(s["girdi"])}}}
def eski_kayit(v, k):
    return {"gorunum": {"ekran": {"toplam": v.topla(k["veri"])}}}\n`);
  writeFileSync(join(a, "altin.json"), JSON.stringify({ sorular: [[1, 2], [5], [1, 1, 1]].map((girdi, i) => ({ id: `g-${i}`, kume: "gundelik", konu: "toplam", girdi, beklenen: { toplam: girdi.reduce((x, y) => x + y) } })) }));
  writeFileSync(join(a, "eski-kayit/v1.json"), JSON.stringify([{ id: "v1/a", veri: [2, 3], beklenen: { toplam: 5 } }]));
  return k;
};
const calistir = (yeni, eski, dil) => {
  const a = join(yeni, "tests/altin");
  const r = spawnSync(process.execPath, [fileURLToPath(new URL("yaris.mjs", import.meta.url)), "--uyarlayici", join(a, `uyarlayici.${dil}`), "--sorular", join(a, "altin.json"), "--eski-kayit", join(a, "eski-kayit"),
    "--yayindaki", join(eski, "tests/altin"), "--yeni", yeni, "--eski", eski], { encoding: "utf8" });
  return { kod: r.status, metin: r.stdout + r.stderr };
};
const DOGRU = "x.reduce((a, b) => a + b, 0)", BOZUK = "x.reduce((a, b) => a + b, 0) - (x.length > 2)";
for (const dil of ["mjs", "py"]) test(`uçtan uca, uyarlayici.${dil}: aynı kod yeşil, bozulan kod kırmızı, düzenek değişikliği özette`, () => {
  const ana = kur(DOGRU), pr = kur(DOGRU), bozuk = kur(BOZUK), cokuk = kur("yok(x)");
  const iyi = calistir(pr, ana, dil);
  assert.equal(iyi.kod, 0, iyi.metin);
  assert.equal(iyi.metin.trim().split("\n").length, 1, iyi.metin);
  const kotu = calistir(bozuk, ana, dil);
  assert.equal(kotu.kod, 1, kotu.metin);
  assert.match(kotu.metin, /g-2.*beklenen 3, eski 3, \*\*yeni 2/);
  assert.equal(calistir(cokuk, ana, dil).kod, 1, "çöken kod yeşil sayılmaz");
  writeFileSync(join(pr, `tests/altin/uyarlayici.${dil}`), readFileSync(join(pr, `tests/altin/uyarlayici.${dil}`), "utf8") + (dil === "py" ? "# x\n" : "// x\n"));
  writeFileSync(join(pr, "tests/altin/eski-kayit/v1.json"), JSON.stringify([{ id: "v1/a", veri: [2, 4], beklenen: { toplam: 6 } }]));
  const degisen = calistir(pr, ana, dil);
  assert.equal(degisen.kod, 0, degisen.metin);
  assert.match(degisen.metin, new RegExp(`DEĞİŞEN DOSYA: uyarlayici\\.${dil}, eski-kayit/v1\\.json`));
  for (const k of [ana, pr, bozuk, cokuk]) rmSync(k, { recursive: true });
});
test("hesap boş ya da az alan döndürürse kırmızı; yeni alan serbest", () => {
  const a = soru("s1"), dar = { ...a, beklenen: { genel: { a: 10 } } }, genis = { ...a, beklenen: { genel: { a: 10, b: 2, c: 1 } } };
  assert.deepEqual(beklenenAzalan([a], [dar]), { b: 1 });
  assert.deepEqual(beklenenAzalan([a], [{ ...dar, girdi: 9 }]), { b: 1 }, "girdisi de değişse kimlikten bulunur");
  assert.deepEqual(beklenenAzalan([a], [genis]), {});
  assert.equal(duzenekFarki({ azalan: { b: 1 } }).kirmizi.length, 1);
  assert.equal(duzenekFarki({ azalan: { b: 1 }, bilinen: { alan: [{ ad: "b", neden: "ekrandan kalktı" }] } }).kirmizi.length, 0);
  assert.deepEqual(bosBeklenen([a, { ...a, id: "s2", beklenen: { genel: {} } }]), ["s2"]);
});
test("hakem yumuşatılırsa kırmızı; gerekçe alan adıyla yazılır; ana dalın tanımadığı soru ve alan sayılmaz", () => {
  const s = [soru("s1"), soru("s2")], sert = { s1: cevap(9), s2: { hata: "çöktü: iz" } }, kor = { s1: cevap(10), s2: cevap(9) }, f = hakemFarki(s, sert, kor);
  assert.deepEqual(f, { fark: { a: ["s1"] }, kosmayan: 1 });
  assert.equal(duzenekFarki({ hakem: f }).kirmizi.length, 1);
  const g = duzenekFarki({ hakem: f, bilinen: { hakem: [{ ad: "a", neden: "satır bölme" }] } });
  assert.ok(!g.kirmizi.length && /HAKEM YUMUŞADI/.test(g.buyuk.join()));
  assert.deepEqual(hakemFarki(s, sert, sert).fark, {});
});
test("uçtan uca: hatayı gizleyen hakem değişikliği yeşil geçmez, dosyanın adı yazılır", () => {
  const ana = kur(DOGRU), pr = kur(BOZUK), u = "tests/altin/uyarlayici.mjs", yargi = "export const yargi = (x, veri) => x;\n";
  for (const k of [ana, pr]) {
    writeFileSync(join(k, "tests/altin/hesap.mjs"), yargi);
    const m = readFileSync(join(k, u), "utf8");
    writeFileSync(join(k, u), 'import { yargi } from "./hesap.mjs";\n' + m.replace(/toplam: ([^}]+)\}/, (_, x) => `toplam: yargi(${x.trim()}, s?.veri ?? 0) }`));
  }
  assert.equal(calistir(pr, ana, "mjs").kod, 1, "hakem aynıyken hata görünür");
  writeFileSync(join(pr, "tests/altin/hesap.mjs"), "export const yargi = (x) => (x === 2 ? 3 : x);\n"); // hatayı örten hakem
  const r = calistir(pr, ana, "mjs");
  assert.match(r.metin, /DEĞİŞEN DOSYA: hesap\.mjs/);
  assert.equal(r.kod, 1, r.metin);
  assert.match(r.metin, /ana daldaki hakemin yanlış dediğine PR'daki hakem demiyor: toplam \(g-2\)/);
  for (const k of [ana, pr]) rmSync(k, { recursive: true });
});
test("esitle.sh yarışı kopyalar, iş akışını bir kez kurar", () => {
  const k = mkdtempSync(join(tmpdir(), "sk-")), sh = fileURLToPath(new URL("esitle.sh", import.meta.url));
  const kos = () => spawnSync("bash", [sh, k, "test/altin", "--python"], { encoding: "utf8" });
  assert.equal(kos().status, 0);
  const akis = join(k, ".github/workflows/surekli-kontrol.yml"), metin = readFileSync(akis, "utf8");
  assert.match(metin, /ALTIN: test\/altin\n  UYARLAYICI: uyarlayici\.py\n/);
  assert.ok(readFileSync(join(k, "test/altin/yaris_isci.py"), "utf8").includes("Kaynak: ysfdurak.com/sablonlar/surekli-kontrol/yaris_isci.py"));
  writeFileSync(akis, "benim");
  assert.equal(kos().status, 0);
  assert.equal(readFileSync(akis, "utf8"), "benim");
  assert.notEqual(spawnSync("bash", [sh, k, "a b;c"]).status, 0);
  rmSync(k, { recursive: true });
});
test("uyarı görünüm başına verilebilir: ekranda söylenen, pakette söylenmeyen fark sessizdir", () => {
  const c = (uyari) => ({ gorunum: { ekran: { a: 2 }, paket: { a: 2 } }, uyari });
  assert.equal(denetle({ a: 1 }, c({ ekran: true })).sessiz, true);
  assert.equal(denetle({ a: 1 }, c({ ekran: true, paket: true })).sessiz, false);
});
test("ağır alan: gerekçe geçmez, iki sürümün de yanlış yapması yetmez, yalnız bilinen açık geçer", () => {
  const p = (e, y, bilinen) => yarisi({ sorular: [soru("s1", "zor")], eski: { s1: e }, yeni: { s1: y }, bilinen, agir: ["a"] }).kirmizi.length;
  const kabul = { kabul: [{ soru: "s1", neden: "bilerek" }] }, acik = { acik: [{ soru: "s1", neden: "biliniyor" }] };
  assert.equal(p(cevap(10), cevap(9), kabul), 1);
  assert.equal(p(cevap(10), cevap(10, 3), kabul), 0, "ağır olmayan alanda gerekçe geçer");
  assert.equal(p(cevap(9), cevap(9)), 1);
  assert.equal(p(cevap(9), cevap(9), acik), 0);
  assert.equal(p(cevap(10), cevap(9), acik), 1, "listede olsa da doğruyken bozulan kırmızıdır");
});
