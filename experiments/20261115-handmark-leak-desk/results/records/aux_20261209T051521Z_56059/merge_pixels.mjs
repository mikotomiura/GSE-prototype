// 分けて回した p.ndjson を、1 本で回したときと同じ並び・同じヘッダの形に戻す
import { readFileSync, writeFileSync } from "node:fs";
const [out, ...parts] = process.argv.slice(2);
let head = null; const lines = [];
for (const p of parts) { const ls = readFileSync(p, "utf8").split("\n").filter((l) => l !== "");
  const h = JSON.parse(ls[0]); if (h.kind !== "header" || h.windows !== ls.length - 1) throw new Error("bad part " + p);
  if (head === null) head = h; else for (const k of ["samples","w","h","gx","gy"]) if (h[k] !== head[k]) throw new Error("header mismatch");
  lines.push(...ls.slice(1)); }
const H = { kind: "header", samples: head.samples, windows: lines.length, w: head.w, h: head.h, gx: head.gx, gy: head.gy };
writeFileSync(out, [JSON.stringify(H), ...lines].join("\n") + "\n");
