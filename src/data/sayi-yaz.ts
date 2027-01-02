// Üretilen proje sayısını metne yazar: 2.015 (TR), 2,015 (EN). Kaynak ve kurallar: docs/SAYILAR.md
import { PROJE_SAYILARI } from './proje-sayilari.mjs';

function sayi(depo: string, alan: string): number {
  const n = (PROJE_SAYILARI as Record<string, Record<string, number>>)[depo]?.[alan];
  if (!Number.isInteger(n)) throw new Error(`proje-sayilari.mjs içinde ${depo}.${alan} yok`);
  return n;
}
export const sayiTr = (depo: string, alan: string) => sayi(depo, alan).toLocaleString('tr-TR');
export const sayiEn = (depo: string, alan: string) => sayi(depo, alan).toLocaleString('en-US');
