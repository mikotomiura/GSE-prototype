// frames.bin を窓の境目で K 窓ずつに分ける（readFrames と同じ並びを読む・中身は変えない）
import { readFileSync, writeFileSync } from "node:fs";
import { CELLS } from "../../src/components/handmarkStageTrace.ts";
const [path, K, outPrefix] = [process.argv[2], Number(process.argv[3]), process.argv[4]];
const buf = readFileSync(path); const dv = new DataView(buf.buffer, buf.byteOffset, buf.byteLength);
let o = 0, start = 0, cur = null, nw = 0, chunk = 0; const outs = [];
const cut = (end) => { const f = `${outPrefix}.${String(chunk).padStart(4, "0")}`; writeFileSync(f, buf.subarray(start, end)); outs.push(f); chunk++; start = end; };
while (o < buf.byteLength) {
  const fs = o; const id = dv.getUint32(o, true);
  if (id !== cur) { if (cur !== null && nw % K === 0) cut(fs); cur = id; nw++; }
  o += 4 + 8 + 32 + 4; const hf = dv.getUint8(o); o += 1; if (hf === 1) o += CELLS * 3; else if (hf !== 0) throw new Error("bad");
  const n = dv.getUint8(o); o += 1 + 10 * n;
}
if (o !== buf.byteLength) throw new Error("trailing");
cut(o); console.log(JSON.stringify({ windows: nw, chunks: outs.length }));
