// Nöbetçi kalp atışı: "nobetci <epoch> <zaman>" satırından kaç dakika geçtiği (okunamazsa null).
// saglik-kontrolu.mjs kullanır; test: node --test scripts/kalp.test.mjs
export const kalpYasi = (govde, simdi = Date.now()) => {
  const m = String(govde).match(/nobetci (\d{9,})/);
  return m ? Math.max(0, Math.round((simdi / 1000 - Number(m[1])) / 60)) : null;
};
