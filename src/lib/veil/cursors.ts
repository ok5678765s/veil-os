/**
 * Veil cursors — the chat-shop mouse-cursor catalog (2026-11-14).
 *
 * Every sprite is built from the OWNER'S REAL ART (the deco assets
 * extracted from their picker-grid screen recording + their direct
 * uploads) by scripts/gen-cursors.py — deliberately NOT AI-generated
 * imagery (owner directive: "replace AI ones with these"). Regenerate
 * with `python3 scripts/gen-cursors.py` after touching the deco set.
 *
 * This module is CLIENT-SAFE on purpose: it must never import the db
 * (prisma) or anything server-only — both the shop route and the React
 * components import it. The server-side ownership ledger lives in
 * src/lib/veil/shop.ts, which imports THIS file for the catalog.
 */

export type CursorDef = {
  /** the catalog/equip id — also the account's ChatAccount.cursorId value */
  id: string
  label: string
  /** one-line description the shop card shows under the preview */
  desc: string
  price: number
  /** public sprite path (48×48 PNG, arrow + real art) */
  src: string
  /** hotspot — the arrow tip, top-left of every sprite */
  hx: number
  hy: number
}

/** All 12 cursors, real art only. Prices follow the accessory economy. */
export const CURSORS: CursorDef[] = [
  { id: "catears", label: "Cat Ears", desc: "Black kitty ears, pink inside", price: 1500, src: "/cursors/cr-catears.png", hx: 2, hy: 2 },
  { id: "sprout", label: "Sprout", desc: "A little plant leads the way", price: 1500, src: "/cursors/cr-sprout.png", hx: 2, hy: 2 },
  { id: "clover", label: "Clover", desc: "Lucky green clover", price: 1600, src: "/cursors/cr-clover.png", hx: 2, hy: 2 },
  { id: "lightning", label: "Lightning", desc: "A crackling gold bolt", price: 1700, src: "/cursors/cr-lightning.png", hx: 2, hy: 2 },
  { id: "stars", label: "Starfield", desc: "Purple stars trail your pointer", price: 1800, src: "/cursors/cr-stars.png", hx: 2, hy: 2 },
  { id: "potion", label: "Potion", desc: "Blue jar, always full", price: 1900, src: "/cursors/cr-potion.png", hx: 2, hy: 2 },
  { id: "fur", label: "Fur Puff", desc: "Fluffy white winter halo", price: 2000, src: "/cursors/cr-fur.png", hx: 2, hy: 2 },
  { id: "wolf", label: "Wolf Pup", desc: "A gray wolf at your pointer", price: 2200, src: "/cursors/cr-wolf.png", hx: 2, hy: 2 },
  { id: "wreath", label: "Laurel", desc: "Champion's laurel ring", price: 2400, src: "/cursors/cr-wreath.png", hx: 2, hy: 2 },
  { id: "arch", label: "Rainbow", desc: "A rainbow arc rides along", price: 2600, src: "/cursors/cr-arch.png", hx: 2, hy: 2 },
  { id: "snowglobe", label: "Snow Globe", desc: "Snowing forever, even here", price: 2800, src: "/cursors/cr-snowglobe.png", hx: 2, hy: 2 },
  { id: "santa", label: "Santa", desc: "Jingle-ready red hat", price: 3000, src: "/cursors/cr-santa.png", hx: 2, hy: 2 },
]

export const CURSOR_BY_ID: Record<string, CursorDef> = Object.fromEntries(
  CURSORS.map((c) => [c.id, c]),
)

/** The CSS cursor value for an equipped cursor id (null → default). */
export function cursorCss(cursorId: string | null | undefined): string | null {
  const c = cursorId ? CURSOR_BY_ID[cursorId] : undefined
  if (!c) return null
  return `url("${c.src}") ${c.hx} ${c.hy}, auto`
}
