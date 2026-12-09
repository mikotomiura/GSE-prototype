#!/usr/bin/env bash
# check-s1-release-readiness.sh — 段 1（ADR-043）の配布物を **配る前** に通す門。
#
# 何を見るか（.steering/20261107-gse-m5-s1-replay-gate/design.md の「PR 2」）:
#   [1] 組み立てと launcher: 段 1 の印（s1.mode の中身 audience=<--audience の値>）を段 1 の分岐の中で両 OS に書く／
#       eh3.mode を書かない／段 1 の launcher がプローブを止める環境変数を付けない・BOM・CRLF・chcp が先。
#   [2] リリースタグ: 段 1 の実装（s1.rs・s1_driver.rs）を含むタグがあり、その後にコードが動いていない。
#       タグは門を回したチェックアウトの今の枝のリモート（origin/<枝>）の祖先で、リモートにあるものから選び、
#       HEAD と origin/<枝> のどちらでもタグの後にコードが動いていないことを見る（段 1 は main でなく枝から配る）。
#       そのタグが手跡（ADR-051）の実装（handmark_store.rs・handmark_driver.rs）も含む。
#   [3] 同意: 本人用（--audience self）は段 1 の同意文書の承認を求めない（計画の判断 5）。
#       他の参加者向け（--audience participants）は承認の印を求める。
#   [4] 配布物（--dist ごと・フォルダか zip）: o1.mode と s1.mode があり g1.mode と eh3.mode が無い
#       （計画の判断 7）／s1.mode の中身が audience に合う（本人用の配布物を他の参加者向けの門で弾く）／
#       .bat がプローブを止める環境変数を付けない／gse-next の実体が段 1 と手跡を知っている／
#       根に手跡の割付の表（handmark_assignment.json）と .sha256 があり、SHA-256 が合う
#       （表は参加者ごとに置くもので共通の zip には入らない。zip だけを渡すと赤。表を置いたフォルダを渡す）／
#       送り先（根の g1-submit.json）が O1 の受け口の設定と JSON で一致する（2026-12-09・G1 の受け口との取り違え）。
#       基準は --o1-ref。省くと本線のチェックアウト（git の共通ディレクトリの親）の Form_O1/o1_submit.json。値は出さない。
#
# 使い方:
#   bash scripts/check-s1-release-readiness.sh --audience self --dist <Windows の zip> --dist <macOS の zip>
#     （片方の OS だけを配るときは --os-only windows|macos）
#   bash scripts/check-s1-release-readiness.sh --audience participants --consent <段 1 の同意文書> --dist …
#   bash scripts/check-s1-release-readiness.sh --selftest   # 門自身を壊して赤になるか測る
#   （--o1-ref <O1 の受け口の設定> で送り先の基準を明示できる。既定は本線のチェックアウトの Form_O1/o1_submit.json）
#
# 終了コード: 0 = 配ってよい / 1 = まだ配れない / 2 = 引数が不正
#
# 限界: 組み立ての本文は静的に読む（主の防御は組み立ての展開後の検査とこの門の [4] の実体の検査）。
#   アプリは s1.mode の中身を読まないので、本人用の配布物をこの門を通さずに他の人へ渡すことや、
#   中身を書き換えて渡すことは防げない（`audience=` はラベル。防ぐのは門を通す運用）。
#   [2] は今の枝の中だけで判定するので、main だけに入った修正を配る枝が取り込んでいるかは見ない（2026-12-07 の方針の帰結）。
#   配布物のバイナリが [2] のタグから作られたことは確かめない（実体に段 1 の文字列があることだけを見る）。
#   手跡も実体の文字列で見るだけで、帯が描かれるかは見ない（Windows の手跡の表示が通ったかは ADR-052 D5 の運用で守る）。
#   割付の表は SHA-256 と JSON として読めることだけを見て、中身の妥当性（アプリの validate）は見ない。
# Windows では git-bash から実行すること。

set -uo pipefail

MODE=main
AUDIENCE=""
CONSENT=""
DISTS=()
OS_ONLY=""
O1_REF=""
while [ $# -gt 0 ]; do
  case "$1" in
    --selftest) MODE=selftest; shift ;;
    --audience)
      [ $# -ge 2 ] || { echo "--audience に値がありません（self か participants）" >&2; exit 2; }
      AUDIENCE="$2"; shift 2 ;;
    --consent)
      [ $# -ge 2 ] || { echo "--consent に値がありません" >&2; exit 2; }
      CONSENT="$2"; shift 2 ;;
    --dist)
      [ $# -ge 2 ] || { echo "--dist に値がありません" >&2; exit 2; }
      DISTS+=("$2"); shift 2 ;;
    --o1-ref)
      [ $# -ge 2 ] || { echo "--o1-ref に値がありません" >&2; exit 2; }
      O1_REF="$2"; shift 2 ;;
    # 片方の OS だけを配るときに明示する（既定は Windows と macOS の両方を求める・/cross-review LOW）。
    --os-only)
      [ $# -ge 2 ] || { echo "--os-only に値がありません（windows か macos）" >&2; exit 2; }
      case "$2" in windows|macos) OS_ONLY="$2" ;; *) echo "--os-only は windows か macos" >&2; exit 2 ;; esac
      shift 2 ;;
    -h|--help) sed -n '1,26p' "$0"; exit 0 ;;
    # 知らない引数を黙って無視しない（打ち間違いが「緑だった」に化ける）。
    *) echo "知らない引数: $1" >&2; exit 2 ;;
  esac
done

if [ "$MODE" = main ]; then
  case "${AUDIENCE}" in
    self|participants) : ;;
    *) echo "--audience に self か participants を渡すこと（受け取った値: '${AUDIENCE}'）" >&2; exit 2 ;;
  esac
  if [ "${#DISTS[@]}" -eq 0 ]; then
    echo "--dist に配布物（zip かフォルダ）を 1 つ以上渡すこと" >&2; exit 2
  fi
fi

SCRIPT_PATH="$(cd "$(dirname "$0")" && pwd)/$(basename "$0")"
# --dist・--consent の相対パスは呼び出した場所から解く。
CALL_DIR="$(pwd)"
cd "$(dirname "$0")/.." || { echo "リポジトリ直下へ移動できません" >&2; exit 1; }
# 送り先の基準（O1 の受け口の設定）。git に無く本線のチェックアウトにだけある（2026-12-09）。
if [ -n "${O1_REF}" ]; then
  case "${O1_REF}" in /*) O1_REF_ABS="${O1_REF}" ;; *) O1_REF_ABS="${CALL_DIR}/${O1_REF}" ;; esac
else
  O1_REF_ABS=""
  common_="$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null)" \
    && O1_REF_ABS="$(cd "${common_}/.." && pwd)/Form_O1/o1_submit.json"
fi

PASS=0; FAIL=0
ok()    { echo "  ✅ $*"; PASS=$((PASS+1)); }
ng()    { echo "  ❌ $*"; FAIL=$((FAIL+1)); }
head_() { echo; echo "[$1] $2"; }

EXP="experiments/20260801-controlled-friction-task"
BUILD="${EXP}/make-common-app-zip.sh"
BUILD_G1="${EXP}/make-distribution.sh"
LAUNCHER="${EXP}/launch-s1-windows.bat"
SETUP_MAC="${EXP}/初回セットアップ_mac.sh"

# 門の本文に出る語。⚠️ 検査の対象（組み立て・launcher・配布物）はこのファイルではないので
#   空回りはしないが、selftest が埋める対照は実行時に連結して作る（O1 の門の先例）。
DP_WORD="$(printf '%s%s' 'GSE_DISABLE' '_PROBES')"
# `${M}` の形も拾う。分岐の行は「印を書く 1 文だけ」の形に限る（後ろに別の文を続けた行を許さない・点検 LOW）。
S1_WRITE_RE='(>|tee|cp|touch|mv)[^#]*\$\{?[A-Za-z_]+\}?"?/s1\.mode'
EH3_WRITE_RE='(>|tee|cp|touch|mv)[^#]*\$\{?[A-Za-z_]+\}?"?/eh3\.mode'
# 許す書き出しは次の 2 行だけ（前後の空白を除いて完全一致）。
# 2026-12-07: 中身は `--audience` の値（self か participants。組み立てがそれ以外を拒む）。
S1_ALLOWED_M="$(printf '[ "$MODE" = s1 ] && printf %s%s%s %s > "$M/s1.mode"' "'" '%s\n' "'" '"audience=${S1_AUDIENCE}"')"
S1_ALLOWED_W="$(printf '[ "$MODE" = s1 ] && printf %s%s%s %s > "$W/s1.mode"' "'" '%s\n' "'" '"audience=${S1_AUDIENCE}"')"
trim_ () { sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//'; }

abs_path_ () { case "$1" in /*) printf '%s' "$1" ;; *) printf '%s/%s' "${CALL_DIR}" "$1" ;; esac; }
# コメントでない行（CR を落とす）。
code_lines_ () { [ -f "$1" ] && tr -d '\r' < "$1" | grep -vE '^[[:space:]]*#' || true; }

# launcher のバイト形式と中身を python で見る（BOM・全行 CRLF・chcp が最初の非 ASCII の行より前・
# コメントでない行に環境変数・eh3.mode の中断）。出力は「KEY=値」の行。
launcher_facts_ () {
  python3 - "$1" "${DP_WORD}" <<'PY'
import re, sys
p, word = sys.argv[1], sys.argv[2].lower()
try:
    b = open(p, "rb").read()
    print("BOM=%d" % b.startswith(b"\xef\xbb\xbf"))
    body = b[3:] if b.startswith(b"\xef\xbb\xbf") else b
    lf = body.count(b"\n"); crlf = body.count(b"\r\n")
    print("CRLF=%d" % (lf > 0 and lf == crlf))
    lines = body.decode("utf-8", "replace").replace("\r\n", "\n").split("\n")
    chcp = next((i for i, l in enumerate(lines) if re.match(r"\s*chcp\s+65001", l, re.I)), None)
    nonascii = next((i for i, l in enumerate(lines) if any(ord(c) > 127 for c in l)), None)
    print("CHCP_FIRST=%d" % (chcp is not None and (nonascii is None or chcp < nonascii)))
    code = [l for l in lines if not re.match(r"\s*(rem(\s|$)|::)", l, re.I)]
    # Windows の環境変数は大文字小文字を区別しない（2026-11-07 点検 両者一致）。
    print("DISABLE=%d" % any(word in l.lower() for l in code))
    print("EH3_ABORT=%d" % any(re.search(r'if\s+exist\s+"%~dp0eh3\.mode"', l, re.I) for l in code))
    print("DONE=1")
except Exception as e:
    print("ERR=%s" % type(e).__name__)
PY
}

# 配布物（フォルダか zip）を展開せずに読む。zip は 1 段のフォルダに包まれていればその中を根とみなす
# （`__MACOSX/` は無視する）。⚠️ 例外のときは DONE を出さず ERR を出す。呼び出し側は DONE=1 が無ければ赤にする
# （2026-11-07 点検 両者一致の HIGH: 途中で落ちると後ろの検査が緑に倒れていた）。
dist_facts_ () {
  python3 - "$1" "${DP_WORD}" "${LAUNCHER}" "${SETUP_MAC}" "${O1_REF_ABS}" <<'PY'
import hashlib, json, os, re, stat, sys, unicodedata, zipfile
p, word = sys.argv[1], sys.argv[2].lower()
o1_ref = sys.argv[5]
want_bat = open(sys.argv[3], "rb").read() if os.path.isfile(sys.argv[3]) else None
want_setup = open(sys.argv[4], "rb").read() if os.path.isfile(sys.argv[4]) else None
def has_ctl(n):
    return any(ord(c) < 32 or ord(c) == 127 for c in n)
def esc(n):
    return n.encode("unicode_escape").decode()[:80]
MARKERS = ("o1.mode", "s1.mode", "g1.mode", "eh3.mode")
MAX_MEMBER = 1 << 30          # 1 GiB を超えるメンバーは読まない（壊れた・悪い zip で門が落ちないように）
LITS = (b"s1.mode", b"GSE_S1_MODE")
# 手跡（ADR-051）の表の名前。v0.1.41（手跡なし）の実体では 0 回、v0.1.42 では 1 回ずつ（2026-11-17 実測）。
HM_TABLE = "handmark_assignment.json"
HM_SHA = "handmark_assignment.sha256"
HM_LITS = (HM_TABLE.encode(), HM_SHA.encode())
# アプリ（handmark_store.rs の MAX_FILE_BYTES）は 64 KiB を超える表・.sha256 を読まない。
HM_MAX = 64 * 1024
# アプリの Table（deny_unknown_fields）の欄と型。JSON として読めても、この形でなければアプリは表を壊れたとみなす。
def hm_table_ok(o):
    def uint(x, bits):
        return type(x) is int and 0 <= x < (1 << bits)
    def sint(x):
        return type(x) is int and -(1 << 63) <= x < (1 << 63)
    return (type(o) is dict
            and set(o) == {"version", "s1_start_day", "early_days", "late_start_day", "days"}
            and uint(o["version"], 32) and sint(o["s1_start_day"]) and uint(o["early_days"], 32)
            and sint(o["late_start_day"]) and type(o["days"]) is list
            and all(type(d) is bool for d in o["days"]))
# serde_json は重複キー（derive の duplicate field）と整数欄の -0（浮動小数として読む）を拒否する。
# Python の json は後勝ちで受け、-0 を int の 0 にするので、ここで拒否する（/cross-review 2 巡目 両者一致・Claude）。
def hm_no_dup(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)
def hm_int(t):
    if t.startswith("-") and int(t) == 0:
        raise ValueError("negative zero")
    return int(t)
def norm(name):
    # Windows と macOS の既定は大文字小文字を区別しない。Windows は末尾の点と空白を落とす。
    # macOS は濁点・半濁点を分解した形（NFD）で名前を持つので NFC にそろえる（実物の zip で誤って赤になった）。
    return unicodedata.normalize("NFC", name).lower().rstrip(". ")
def zip_name(i):
    # ditto の zip は UTF-8 の印（bit 11）を立てないので、zipfile は cp437 で読んで化かす。UTF-8 で読み直す。
    if i.flag_bits & 0x800:
        return i.filename
    try:
        return i.filename.encode("cp437").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return i.filename
def bat_bad(data):
    t = data.decode("utf-8-sig", "replace").replace("\r\n", "\n")
    return any(word in l.lower() for l in t.split("\n") if not re.match(r"\s*(rem(\s|$)|::)", l, re.I))
def scan(fh):
    found = set(); tail = b""
    while True:
        chunk = fh.read(1 << 20)
        if not chunk:
            break
        buf = tail + chunk
        for lit in LITS + HM_LITS:
            if lit in buf:
                found.add(lit)
        tail = buf[-32:]
    return found
try:
    bad_names = []
    entries = []   # (name, size, opener)
    if os.path.isdir(p):
        for d, dirs, fs in os.walk(p):
            for f in fs + [x for x in dirs if os.path.islink(os.path.join(d, x))]:
                full = os.path.join(d, f)
                rel = os.path.relpath(full, p).replace(os.sep, "/")
                # 名前の制御文字は出力の行を偽れる（/cross-review 2 巡目 Codex P2）。逃がして赤にする。
                if has_ctl(rel):
                    bad_names.append(esc(rel)); continue
                if os.path.islink(full):
                    bad_names.append(esc(rel) + "(link)"); continue
                entries.append((rel, os.path.getsize(full), (lambda full=full: open(full, "rb"))))
    elif zipfile.is_zipfile(p):
        z = zipfile.ZipFile(p)
        infos = [i for i in z.infolist() if not i.is_dir() and not i.filename.startswith("__MACOSX/")]
        raw = [zip_name(i) for i in infos]
        tops = {n.split("/", 1)[0] for n in raw}
        prefix = ""
        if len(tops) == 1 and all("/" in n for n in raw):
            prefix = next(iter(tops)) + "/"
        for i in infos:
            n = zip_name(i)
            if n.startswith("/") or "\\" in n or ".." in n.split("/") or ":" in n \
               or has_ctl(n):
                bad_names.append(esc(n)); continue
            if stat.S_ISLNK(i.external_attr >> 16):      # zip の中のシンボリックリンク（/cross-review Codex P1）
                bad_names.append(esc(n) + "(link)"); continue
            entries.append((n[len(prefix):], i.file_size, (lambda i=i: z.open(i))))
    else:
        print("KIND=bad"); sys.exit(0)
    print("KIND=ok")
    names = [e[0] for e in entries]
    normed = [norm(n) for n in names]
    dups = sorted({n for n in normed if normed.count(n) > 1})
    print("BAD_NAMES=" + ",".join(bad_names + ["dup:" + d for d in dups])[:300])
    by = {norm(e[0]): e for e in entries}
    root = {norm(n) for n in names if "/" not in n}
    for m in MARKERS:
        print("HAS_%s=%d" % (m.split(".")[0].upper(), m in root))
    # 小文字の完全一致でない印（`S1.mode` など）と、根以外の階層の印は赤にする。
    odd = [n for n in names if "/" not in n and norm(n) in MARKERS and n != norm(n)]
    deep = [n for n in names if "/" in n and norm(n.rsplit("/", 1)[1]) in MARKERS]
    print("ODD_MARKERS=" + ",".join(odd + deep)[:300])
    big = [n for n, size, _ in entries if size > MAX_MEMBER]
    print("BIG=" + ",".join(big)[:300])
    if "s1.mode" in root:
        with by["s1.mode"][2]() as fh:
            body = fh.read(4096).decode("utf-8", "replace").strip()
        print("S1_BODY=" + "".join(c for c in body if c.isprintable())[:80])
    # README のドラフトの印（2026-12-07・3 名向けの README は承認の後に配る）。
    # 段 1 の語（O1 の README と見分ける・/cross-review 1 巡目）。
    draft = 0; s1words = 0
    for key in ("readme_先に読む.txt",):
        if key in by and by[key][1] <= MAX_MEMBER:
            with by[key][2]() as fh:
                text = fh.read().decode("utf-8", "replace")
            draft |= "【ドラフト・未承認】" in text
            s1words = int(all(w in text for w in ("s1.mode", "handmark_assignment.json")))
    print("README_S1WORDS=%d" % s1words)
    print("README_FOUND=%d" % ("readme_先に読む.txt" in by))
    print("README_DRAFT=%d" % draft)
    launchers = [e for e in entries if norm(e[0]).endswith((".bat", ".cmd"))]
    print("BATS=%d" % len([e for e in launchers if "/" not in e[0]]))
    bad = []
    for n, size, op in launchers:
        if size > MAX_MEMBER:
            continue
        with op() as fh:
            if bat_bad(fh.read()):
                bad.append(n)
    print("BAT_DISABLE=" + ",".join(sorted(bad))[:300])
    print("WINDOWS=%d" % ("gse-next.exe" in root))
    print("MACOS=%d" % ("gse-next.app/contents/macos/gse-next" in by))
    # 自動送信に要るファイル（/cross-review 両者一致）。中身は読まない（secret を含む）。
    # 0 バイトは無いものとみなす（/cross-review 2 巡目 LOW）。
    need = ["g1-submit.json"]
    if "gse-next.exe" in root:
        need += ["gse-submit.exe", "pubkey.txt"]
    if "gse-next.app/contents/macos/gse-next" in by:
        need += ["gse-next.app/contents/macos/gse-submit", "gse-next.app/contents/resources/resources/pubkey.txt"]
    print("MISSING=" + ",".join(n for n in need if n not in by or by[n][1] == 0))
    # 送り先が O1 の受け口の設定と JSON で一致するか（2026-12-09）。★ 中身は比べるだけで、値は 1 文字も出さない。
    # CFG: ok / mismatch / missing（配布物に無い）/ noref（基準が無い）/ unreadable（どちらかが JSON でない）。
    cfg = by.get("g1-submit.json")
    if not os.path.isfile(o1_ref):
        print("CFG=noref")
    elif cfg is None or cfg[1] == 0 or cfg[1] > HM_MAX:
        print("CFG=missing")
    else:
        try:
            with cfg[2]() as fh:
                got_cfg = json.loads(fh.read().decode("utf-8"))
            with open(o1_ref, "rb") as fh:
                want_cfg = json.loads(fh.read().decode("utf-8"))
            print("CFG=%s" % ("ok" if got_cfg == want_cfg else "mismatch"))
        except ValueError:
            print("CFG=unreadable")
    # 段 1 の配布物に組み立てが書いたタグ（[2] のタグと照らす・/cross-review 2 巡目 Codex P1）。
    if "s1-release-tag.txt" in root:
        with by["s1-release-tag.txt"][2]() as fh:
            t = fh.read(256).decode("utf-8", "replace").strip()
        print("REL_TAG=" + "".join(c for c in t if c.isprintable())[:80])
    # 根の別の入口（launcher の検査を迂回しうる）。
    other = [n for n in names if "/" not in n and norm(n).endswith((".ps1", ".vbs", ".vbe", ".js", ".wsf", ".lnk", ".com", ".scr", ".pif"))]
    print("OTHER_ENTRY=" + ",".join(esc(n) for n in other)[:300])
    # macOS の初回セットアップは repo の原本とバイト一致。
    if "gse-next.app/contents/macos/gse-next" in by:
        setup = by.get(norm("初回セットアップ_mac.sh"))
        ok_setup = False
        if setup is not None and want_setup is not None and setup[1] <= MAX_MEMBER:
            with setup[2]() as fh:
                ok_setup = fh.read() == want_setup
        print("SETUP_OK=%d" % ok_setup)
    # 根の launcher は repo の段 1 の launcher とバイト一致（空・別物への差し替えを弾く・Codex P2）。
    root_bats = [e for e in launchers if "/" not in e[0]]
    differ = []
    for n, size, op in root_bats:
        with op() as fh:
            if want_bat is None or size > MAX_MEMBER or fh.read() != want_bat:
                differ.append(n)
    print("BAT_DIFFER=" + ",".join(sorted(differ))[:300])
    bins = [by[k] for k in ("gse-next.exe", "gse-next.app/contents/macos/gse-next") if k in by]
    print("BINS=%d" % len(bins))
    lacks = []; hm_lacks = []
    for n, size, op in bins:
        if size > MAX_MEMBER:
            lacks.append(n + ":too-big"); hm_lacks.append(n + ":too-big"); continue
        with op() as fh:
            found = scan(fh)
        lacks += ["%s:%s" % (n, l.decode()) for l in LITS if l not in found]
        hm_lacks += ["%s:%s" % (n, l.decode()) for l in HM_LITS if l not in found]
    print("BIN_LACKS=" + ",".join(lacks))
    print("HM_LACKS=" + ",".join(hm_lacks))
    # 手跡の割付の表と .sha256（根）。読み方はアプリ（analysis/handmark/assignment.rs）に合わせる:
    # 表は JSON（BOM 付きは serde_json が読めないので赤）・.sha256 は BOM を落とした最初の語が 64 桁の 16 進。
    # 表はアプリの Table の欄と型まで見る（NaN・配列・余分な欄は赤・/cross-review 両者一致）。
    # NaN・Infinity は Python では float になり、全部の欄の型の検査で赤になるので、parse_constant は使わない
    # （入れても変異で外して緑のままだった＝働く場面のない守り・2026-11-17 実測）。
    # .sha256 は全文を lossy で読む（アプリは from_utf8_lossy・先頭だけ読むと食い違う・/cross-review Codex）。
    # HM_TABLE: ok / missing / big / json、HM_SHA: ok / missing / big / format / mismatch / skip（表が使えないとき）。
    tbl = by.get(HM_TABLE); shf = by.get(HM_SHA)
    tb = None
    if tbl is None or tbl[1] == 0:
        print("HM_TABLE=missing")
    elif tbl[1] > HM_MAX:
        print("HM_TABLE=big")
    else:
        with tbl[2]() as fh:
            tb = fh.read()
        try:
            ok_t = hm_table_ok(json.loads(tb.decode("utf-8"), object_pairs_hook=hm_no_dup, parse_int=hm_int))
        except ValueError:
            ok_t = False
        if ok_t:
            print("HM_TABLE=ok")
        else:
            print("HM_TABLE=json"); tb = None
    if tb is None:
        print("HM_SHA=skip")
    elif shf is None or shf[1] == 0:
        print("HM_SHA=missing")
    elif shf[1] > HM_MAX:
        print("HM_SHA=big")
    else:
        with shf[2]() as fh:
            st = fh.read().decode("utf-8", "replace").lstrip("\ufeff").split()
        want = st[0] if st else ""
        got = hashlib.sha256(tb).hexdigest()
        if len(want) != 64 or not all(c in "0123456789abcdefABCDEF" for c in want):
            print("HM_SHA=format")
        elif want.lower() != got:
            print("HM_SHA=mismatch")
        else:
            print("HM_SHA=ok")
        print("HM_TABLE_SHA=" + got)
    print("DONE=1")
except SystemExit:
    raise
except Exception as e:
    print("ERR=%s" % type(e).__name__)
PY
}
fact_ () { printf '%s\n' "$1" | sed -n "s/^$2=//p" | head -1; }

run_checks () {

# --- 1. 組み立てと launcher ----------------------------------------------------
head_ 1 "組み立てと launcher（${BUILD}・${LAUNCHER}）"
if [ ! -f "${BUILD}" ]; then
  ng "組み立てが無い: ${BUILD}"
else
  s1w=$(code_lines_ "${BUILD}" | grep -E "${S1_WRITE_RE}" || true)
  s1w_t=$(printf '%s\n' "${s1w}" | grep . | trim_ || true)
  s1w_bad=$(printf '%s\n' "${s1w_t}" | grep . | grep -vxF -e "${S1_ALLOWED_M}" -e "${S1_ALLOWED_W}" || true)
  if [ -n "${s1w_bad}" ]; then
    ng "組み立てに段 1 の分岐の外で s1.mode を書く行がある（O1 の配布物に入りうる）:
$(printf '%s\n' "${s1w_bad}" | sed 's/^/        /')"
  elif printf '%s\n' "${s1w_t}" | grep -qxF -e "${S1_ALLOWED_M}" \
       && printf '%s\n' "${s1w_t}" | grep -qxF -e "${S1_ALLOWED_W}"; then
    ok "組み立てが段 1 の印（audience=<--audience の値>）を macOS と Windows の両方に段 1 の分岐で書く"
  else
    ng "組み立てが段 1 の印（audience=<--audience の値>）を macOS と Windows の両方に書いていない"
  fi
  # case の枝ごとに切り出して見る（o1 の枝に紛れると O1 の配布物から環境変数が消える・/cross-review LOW）。
  branch_ () { tr -d '\r' < "${BUILD}" | awk -v b="$1" '$0 ~ "^  "b"\\)" { f = 1; next } f && (/^    ;;/ || /^  [a-z0-9|*]+\)/ || /^esac/) { f = 0 } f'; }
  if branch_ s1 | grep -qF 'WIN_LAUNCHER_SRC="$HERE/launch-s1-windows.bat"' \
     && ! branch_ o1 | grep -qF 'launch-s1-windows.bat' && ! branch_ g1 | grep -qF 'launch-s1-windows.bat'; then
    ok "組み立ての段 1 が段 1 の launcher を入れる"
  else
    ng "組み立ての段 1 が段 1 の launcher（launch-s1-windows.bat）を入れていない"
  fi
fi
eh3w=""
for f in "${BUILD}" "${BUILD_G1}"; do
  eh3w="${eh3w}$(code_lines_ "$f" | grep -E "${EH3_WRITE_RE}" || true)"
done
if [ -n "${eh3w}" ]; then
  ng "組み立てが eh3.mode を書く（段 1 と EH3 の印が同居すると両方が落ちる・計画の判断 7）"
else
  ok "組み立ては eh3.mode を書かない"
fi
if [ ! -f "${LAUNCHER}" ]; then
  ng "段 1 の launcher が無い: ${LAUNCHER}"
elif ! command -v python3 > /dev/null 2>&1; then
  ng "python3 が無いので launcher を検査できない"
else
  lf_=$(launcher_facts_ "${LAUNCHER}")
  if [ "$(fact_ "${lf_}" DONE)" != 1 ]; then
    ng "launcher の検査が最後まで走らなかった（$(fact_ "${lf_}" ERR)）"
  fi
  if [ "$(fact_ "${lf_}" BOM)" = 1 ] && [ "$(fact_ "${lf_}" CRLF)" = 1 ]; then
    ok "launcher が BOM ＋ 全行 CRLF"
  else
    ng "launcher のバイト形式が BOM ＋ 全行 CRLF でない（日本語の Windows で化ける）"
  fi
  if [ "$(fact_ "${lf_}" CHCP_FIRST)" = 1 ]; then
    ok "launcher の chcp 65001 が日本語より前"
  else
    ng "launcher の chcp 65001 が日本語の行より後か、無い"
  fi
  if [ "$(fact_ "${lf_}" DISABLE)" != 0 ]; then
    ng "launcher がプローブを止める環境変数を付けている（計画の判断 6・段 1 では付けない）か、判定できなかった"
  else
    ok "launcher はプローブを止める環境変数を付けない"
  fi
  if [ "$(fact_ "${lf_}" EH3_ABORT)" = 1 ]; then
    ok "launcher が eh3.mode の同居で中断する"
  else
    ng "launcher が eh3.mode の同居を確かめていない（計画の判断 7）"
  fi
fi

# --- 2. リリースタグ ------------------------------------------------------------
head_ 2 "リリースタグ（段 1 の実装を含み、その後にコードが動いていない）"
s1_tag=""
if ! git rev-parse --git-dir > /dev/null 2>&1; then
  ng "git リポジトリではないので、段 1 を含むタグを確かめられない"
else
  # 比べる先は、この門を回したチェックアウトの今の枝（2026-12-07・研究者の選択）。段 1 は main に入れずに
  #   枝（本人の線 feature/s1-v050・3 名の版 release/s1-n3-2-rc）から配るので、main と比べると配る版のタグを
  #   いつも飛ばしてしまう（.steering/20261207-s1-participants-build/ 判断 5）。
  # 手元の origin/<枝> がリモートの <枝> と同じかを先に確かめる（両方の参照が古いと誤って緑になる・/cross-review 2 巡目 MEDIUM）。
  # ⚠️ ネットワークが無い・origin が無い・枝が切り離されている・枝がリモートに無いときは判定できないので赤。
  branch=$(git symbolic-ref --short -q HEAD 2>/dev/null || true)
  if [ -z "${branch}" ]; then
    ng "HEAD が枝に付いていない（切り離された HEAD）。配る版の枝をチェックアウトして回す"
  elif ! git remote get-url origin > /dev/null 2>&1; then
    ng "origin が無いので、リモートの ${branch} と比べられない"
  else
    remote_sha=$(git ls-remote origin "refs/heads/${branch}" 2>/dev/null | cut -f1 || true)
    local_sha=$(git rev-parse --verify --quiet "refs/remotes/origin/${branch}^{commit}" 2>/dev/null || true)
    if [ -z "${remote_sha}" ]; then
      ng "リモートの ${branch} を読めない（ネットワークか権限か、枝を push していない）。読めるところで走らせる"
    elif [ "${remote_sha}" != "${local_sha}" ]; then
      ng "手元の origin/${branch} がリモートの ${branch} と違う（先に git fetch origin を走らせる）"
    else
      ok "手元の origin/${branch} はリモートの ${branch} と同じ"
    fi
  fi
  # 比較先は HEAD と origin/<枝> の両方（手元の未 push の変更とリモートの変更のどちらも拾う・/cross-review Codex P2 の形）。
  cmp_refs=""
  if [ -n "${branch}" ]; then
    # origin/<枝> は完全な名前で引く（同名のタグや手元の枝に取り違えない・/cross-review LOW）。
    for r in HEAD "refs/remotes/origin/${branch}"; do
      if git rev-parse --verify --quiet "${r}^{commit}" > /dev/null 2>&1; then cmp_refs="${cmp_refs} ${r}"; fi
    done
  fi
  # 段 1 の実装を含む v* のタグのうち、リモートの枝（origin/<枝>）の祖先で、リモートにも同じコミットで
  # ある最も新しいもの（手元だけで切ったタグや push していないコミットの上のタグを選ばない・2026-12-07 /cross-review MEDIUM）。
  # それより新しい祖先でないタグは注意として出す（試し用の枝のタグで止まらない・/cross-review 2 巡目 LOW）。
  skipped=""
  while IFS= read -r t; do
    [ -n "$t" ] || continue
    git cat-file -e "${t}:src-tauri/src/s1.rs" 2>/dev/null \
      && git cat-file -e "${t}:src-tauri/src/s1_driver.rs" 2>/dev/null || continue
    anc=0
    if [ -n "${branch}" ] && git merge-base --is-ancestor "${t}" "refs/remotes/origin/${branch}" 2>/dev/null; then
      t_local=$(git rev-parse --verify --quiet "refs/tags/${t}^{commit}" 2>/dev/null || true)
      t_remote=$(git ls-remote origin "refs/tags/${t}^{}" "refs/tags/${t}" 2>/dev/null | awk '{print $1}' | tail -1 || true)
      [ -n "${t_local}" ] && [ "${t_local}" = "${t_remote}" ] && anc=1
    fi
    if [ "${anc}" = 1 ]; then s1_tag="$t"; break; fi
    skipped="${skipped} ${t}"
  done <<< "$(git tag -l 'v*' --sort=-v:refname 2>/dev/null)"
  [ -z "${skipped}" ] || echo "  （注意）段 1 を含むがリモートの枝（${branch}）の祖先でないかリモートに無いタグを飛ばした:${skipped}"
  if [ -z "${cmp_refs}" ]; then
    ng "比較先（HEAD / origin/<枝>）が解決できないため、タグの鮮度を判定できない"
  elif [ -z "${s1_tag}" ]; then
    ng "段 1 の実装（s1.rs・s1_driver.rs）を含みこの枝（${branch}）の祖先であるリリースタグが 1 つも無い（s1.mode を置いても問いが出ない）"
  else
    # 見る範囲は配るバイナリに入りうるもの全部（src-tauri の全体・フロントエンドとそのビルドの設定・依存の固定）。
    # ⚠️ src-tauri/tests だけの変更でも「古い」になる（数えすぎる側に倒す）。
    stale=""
    for r in ${cmp_refs}; do
      if ! one=$(git log --oneline "${s1_tag}..${r}" -- src-tauri src public index.html package.json \
                   package-lock.json vite.config.ts 'tsconfig*.json' rust-toolchain.toml 2>/dev/null); then
        stale="(git log が失敗した)"; break
      fi
      stale="$(printf '%s\n%s\n' "${stale}" "${one}" | grep . | sort -u || true)"
    done
    stale_n=$(printf '%s' "${stale}" | grep -c . || true)
    if [ "${stale}" = "(git log が失敗した)" ]; then
      ng "タグ ${s1_tag} の後の変更を数えられない（git log が失敗した）"
    elif [ "${stale_n:-0}" -gt 0 ]; then
      ng "リリースタグ ${s1_tag} は古い（タグの後にコードが ${stale_n} コミット動いている。再ビルドして新しいタグを切る）:
$(printf '%s\n' "${stale}" | head -10 | sed 's/^/        /')"
    else
      ok "段 1 の実装を含むリリースタグがある（${s1_tag}）・その後に配布物のコードの変更なし"
    fi
    # 手跡（ADR-051）。タグの選び方は変えない（手跡の無いタグを飛ばすと配布物の s1-release-tag.txt と食い違う）。
    if git cat-file -e "${s1_tag}:src-tauri/src/handmark_store.rs" 2>/dev/null \
       && git cat-file -e "${s1_tag}:src-tauri/src/handmark_driver.rs" 2>/dev/null; then
      ok "リリースタグ ${s1_tag} が手跡の実装（handmark_store.rs・handmark_driver.rs）を含む"
    else
      ng "リリースタグ ${s1_tag} が手跡の実装（handmark_store.rs・handmark_driver.rs）を含まない（後期に手跡が出ない）"
    fi
  fi
fi

# --- 3. 同意 --------------------------------------------------------------------
head_ 3 "同意（${AUDIENCE}）"
if [ "${AUDIENCE}" = self ]; then
  ok "本人用（計画の判断 5）: 段 1 の同意文書の承認は求めない（登録の画面の本人の同意の印で問いを開く）"
  if [ -n "${CONSENT}" ]; then
    ng "本人用に --consent が渡された（本人用か参加者向けかの取り違えを疑う）"
  fi
else
  if [ -z "${CONSENT}" ]; then
    ng "段 1 の同意文書（R4）を --consent で渡していない（他の参加者に配るには承認が要る）"
  else
    cpath="$(abs_path_ "${CONSENT}")"
    if [ ! -f "${cpath}" ]; then
      ng "段 1 の同意文書が無い: ${CONSENT}"
    else
      # 行頭完全一致（説明文の中の印に一致させない）。印は研究者が入れる。
      # フェンス（```）の中の行は数えない。印はちょうど 1 回（点検 MEDIUM）。
      n_mark=$(tr -d '\r' < "${cpath}" | awk '/^[[:space:]]*(```|~~~)/ { f = !f; next } !f' \
                 | grep -cE '^<!-- s1-esm-consent: approved -->[[:space:]]*$' || true)
      if [ "${n_mark:-0}" -eq 1 ]; then
        ok "段 1 の同意文書が研究者に承認されている（s1-esm-consent: approved）"
      elif [ "${n_mark:-0}" -gt 1 ]; then
        ng "段 1 の同意文書に承認の印が ${n_mark} 回ある（1 回だけにする）"
      else
        ng "段 1 の同意文書に承認の印（行頭の <!-- s1-esm-consent: approved -->・フェンスの外）が無い"
      fi
      # 同意の版（条件 18・.steering/20261204-s1-consent-n3-2-conditions/ 判断 4）: 文書の状態の表の
      # 「| 同意の版 | `…` |」と、配る版の S1_PROBE_CONSENT_VERSION（submission.rs）が一致しなければ赤。
      # 本人用の版（s1-self-trial-1）のまま参加者に配る取り違えを止める。
      doc_ver=$(tr -d '\r' < "${cpath}" | sed -n 's/^[>[:space:]]*|[[:space:]]*同意の版[[:space:]]*|[[:space:]]*`\([^`]*\)`.*/\1/p' | head -1)
      src_ver=$(sed -n 's/^pub const S1_PROBE_CONSENT_VERSION: &str = "\([^"]*\)";.*/\1/p' src-tauri/src/submission.rs 2>/dev/null | head -1)
      if [ -z "${doc_ver}" ]; then
        ng "段 1 の同意文書に同意の版（| 同意の版 | \`…\` |）が無い"
      elif [ -z "${src_ver}" ]; then
        ng "src-tauri/src/submission.rs に S1_PROBE_CONSENT_VERSION が見つからない"
      elif [ "${src_ver#s1-self-trial}" != "${src_ver}" ]; then
        ng "配る版の S1_PROBE_CONSENT_VERSION が本人の版（${src_ver}）のまま（参加者に配る版では上げる・条件 18）"
      elif [ "${doc_ver}" != "${src_ver}" ]; then
        ng "同意文書の版 ${doc_ver} と配る版の S1_PROBE_CONSENT_VERSION ${src_ver} が違う（3 名の版を作るときに上げる・条件 18）"
      else
        ok "同意文書の版と配る版の S1_PROBE_CONSENT_VERSION が一致する（${src_ver}）"
      fi
      if grep -q "（実施前に記入）" "${cpath}"; then
        ng "段 1 の同意文書に未記入の欄が残っている（『（実施前に記入）』）"
      else
        ok "段 1 の同意文書に未記入の欄が無い"
      fi
    fi
  fi
fi

# --- 4. 配布物 ------------------------------------------------------------------
head_ 4 "配布物（${#DISTS[@]} 件）"
want_body="audience=${AUDIENCE}"
seen_win=0; seen_mac=0
for d in "${DISTS[@]}"; do
  dp="$(abs_path_ "$d")"
  label="$(basename "$d")"
  if [ ! -e "${dp}" ]; then
    ng "${label}: 配布物が無い: ${d}"; continue
  fi
  if ! command -v python3 > /dev/null 2>&1; then
    ng "${label}: python3 が無いので配布物を検査できない"; continue
  fi
  df_=$(dist_facts_ "${dp}")
  if [ "$(fact_ "${df_}" KIND)" = bad ]; then
    ng "${label}: フォルダでも zip でもない"; continue
  fi
  if [ "$(fact_ "${df_}" DONE)" != 1 ]; then
    ng "${label}: 配布物の検査が最後まで走らなかった（$(fact_ "${df_}" ERR)・読めないメンバーか壊れた zip）"; continue
  fi
  [ -z "$(fact_ "${df_}" BAD_NAMES)" ] && ok "${label}: メンバーの名前に異常が無い（重複・..・制御文字・リンク）" \
    || ng "${label}: メンバーの名前に異常がある: $(fact_ "${df_}" BAD_NAMES)"
  [ -z "$(fact_ "${df_}" ODD_MARKERS)" ] && ok "${label}: 印は根に小文字の名前でだけある" \
    || ng "${label}: 根以外の階層か、大文字を含む名前の印がある: $(fact_ "${df_}" ODD_MARKERS)"
  [ -z "$(fact_ "${df_}" BIG)" ] || ng "${label}: 1 GiB を超えるメンバーがある（読まない）: $(fact_ "${df_}" BIG)"
  [ "$(fact_ "${df_}" HAS_O1)" = 1 ] && ok "${label}: o1.mode がある" \
    || ng "${label}: o1.mode が無い（段 1 は O1 の器の上でだけ立つ）"
  if [ "$(fact_ "${df_}" HAS_S1)" = 1 ]; then
    ok "${label}: s1.mode がある"
    body="$(fact_ "${df_}" S1_BODY)"
    if [ "${body}" = "${want_body}" ]; then
      ok "${label}: s1.mode の中身が ${want_body}"
    elif [ "${AUDIENCE}" = participants ] && [ "${body}" = "audience=self" ]; then
      ng "${label}: 本人用の配布物（audience=self）を他の参加者向けに配ろうとしている（計画の判断 5）"
    else
      ng "${label}: s1.mode の中身が ${want_body} でない（受け取った値: '${body}'）"
    fi
  else
    ng "${label}: s1.mode が無い（問いが出ない）"
  fi
  if [ "${AUDIENCE}" = participants ]; then
    if [ "$(fact_ "${df_}" README_FOUND)" != 1 ]; then
      ng "${label}: 根に README_先に読む.txt が無い"
    elif [ "$(fact_ "${df_}" README_DRAFT)" = 1 ]; then
      ng "${label}: README がドラフト（未承認）のまま（研究者の承認の後に配る・.steering/20261207-s1-participants-build/ 判断 1）"
    else
      ok "${label}: README はドラフトの印が無い"
    fi
    [ "$(fact_ "${df_}" README_S1WORDS)" = 1 ] && ok "${label}: README が段 1 のもの（s1.mode と割付の表を挙げる）" \
      || ng "${label}: README が段 1 のものでない（s1.mode か handmark_assignment.json が無い・O1 の README の取り違え）"
  fi
  [ "$(fact_ "${df_}" HAS_G1)" = 1 ] && ng "${label}: g1.mode が混ざっている（G1 が勝ち、O1 として記録されない）" \
    || ok "${label}: g1.mode が無い"
  [ "$(fact_ "${df_}" HAS_EH3)" = 1 ] && ng "${label}: eh3.mode が混ざっている（段 1 と EH3 の両方が落ちる・計画の判断 7）" \
    || ok "${label}: eh3.mode が無い"
  [ -z "$(fact_ "${df_}" MISSING)" ] && ok "${label}: 自動送信に要るファイルがそろっている" \
    || ng "${label}: 自動送信に要るファイルが無い: $(fact_ "${df_}" MISSING)"
  case "$(fact_ "${df_}" CFG)" in
    ok) ok "${label}: 送り先（g1-submit.json）が O1 の受け口の設定と一致する（値は出さない）" ;;
    mismatch) ng "${label}: 送り先（g1-submit.json）が O1 の受け口の設定と一致しない（G1 の受け口との取り違えを疑う・値は出さない）" ;;
    noref) ng "${label}: O1 の受け口の設定が無いので送り先を照らせない（${O1_REF_ABS}・--o1-ref で渡す）" ;;
    missing) ng "${label}: 送り先（g1-submit.json）が根に無いか、0 バイトか、64 KiB を超える" ;;
    unreadable) ng "${label}: 送り先か O1 の受け口の設定が JSON として読めない" ;;
    *) ng "${label}: 送り先を判定できなかった" ;;
  esac
  [ "$(fact_ "${df_}" WINDOWS)" = 1 ] && seen_win=1
  [ "$(fact_ "${df_}" MACOS)" = 1 ] && seen_mac=1
  rel_tag="$(fact_ "${df_}" REL_TAG)"
  if [ -z "${s1_tag}" ]; then
    ng "${label}: 配布物のタグを照らせない（[2] で段 1 のタグが決まっていない）"
  elif [ "${rel_tag}" = "${s1_tag}" ]; then
    ok "${label}: 配布物は ${s1_tag} から組まれた（s1-release-tag.txt）"
  else
    ng "${label}: 配布物の s1-release-tag.txt が ${s1_tag} でない（受け取った値: '${rel_tag}'・古いバイナリの使い回しを疑う）"
  fi
  [ -z "$(fact_ "${df_}" OTHER_ENTRY)" ] \
    || ng "${label}: 根に launcher の検査を迂回しうる入口がある: $(fact_ "${df_}" OTHER_ENTRY)"
  if [ "$(fact_ "${df_}" MACOS)" = 1 ] && [ "$(fact_ "${df_}" SETUP_OK)" != 1 ]; then
    ng "${label}: macOS の初回セットアップが無いか、repo の原本と一致しない"
  fi
  if [ -n "$(fact_ "${df_}" BAT_DIFFER)" ]; then
    ng "${label}: launcher が repo の段 1 の launcher と一致しない（空・別物への差し替え）: $(fact_ "${df_}" BAT_DIFFER)"
  fi
  bad_bats="$(fact_ "${df_}" BAT_DISABLE)"
  if [ -n "${bad_bats}" ]; then
    ng "${label}: launcher がプローブを止める環境変数を付けている: ${bad_bats}"
  elif [ "$(fact_ "${df_}" WINDOWS)" = 1 ] && [ "$(fact_ "${df_}" BATS)" = 0 ]; then
    ng "${label}: Windows の配布物に launcher（.bat）が無い"
  else
    ok "${label}: launcher はプローブを止める環境変数を付けない"
  fi
  if [ "$(fact_ "${df_}" BINS)" -lt 1 ] 2>/dev/null || [ -z "$(fact_ "${df_}" BINS)" ]; then
    ng "${label}: gse-next の実体が無い（gse-next.exe か gse-next.app）"
  elif [ -n "$(fact_ "${df_}" BIN_LACKS)" ]; then
    ng "${label}: gse-next の実体が段 1 を知らない（無い文字列: $(fact_ "${df_}" BIN_LACKS)）"
  else
    ok "${label}: gse-next の実体に s1.mode と GSE_S1_MODE がある"
  fi
  if [ "$(fact_ "${df_}" BINS)" -ge 1 ] 2>/dev/null; then
    if [ -n "$(fact_ "${df_}" HM_LACKS)" ]; then
      ng "${label}: gse-next の実体が手跡を知らない（無い文字列: $(fact_ "${df_}" HM_LACKS)・手跡の前の版を疑う）"
    else
      ok "${label}: gse-next の実体が手跡の表（handmark_assignment.json・.sha256）を知っている"
    fi
  fi
  case "$(fact_ "${df_}" HM_TABLE)" in
    ok) ok "${label}: 手跡の割付の表（handmark_assignment.json）が根にあり、アプリの表の形（5 つの欄と型）で読める" ;;
    missing) ng "${label}: 手跡の割付の表（handmark_assignment.json）が根に無いか 0 バイト（表は参加者ごとに置く。共通の zip なら、表を置いたフォルダを --dist に渡す）" ;;
    big) ng "${label}: 手跡の割付の表が 64 KiB を超える（アプリは読まない）" ;;
    json) ng "${label}: 手跡の割付の表がアプリの表の形（5 つの欄と型）の JSON として読めない（BOM 付き・NaN・余分な欄も読めない・アプリは表を壊れたとみなす）" ;;
    *) ng "${label}: 手跡の割付の表を判定できなかった" ;;
  esac
  case "$(fact_ "${df_}" HM_SHA)" in
    ok) ok "${label}: 表の SHA-256 が handmark_assignment.sha256 と合う（$(fact_ "${df_}" HM_TABLE_SHA)・記録の値と照らす）" ;;
    missing) ng "${label}: handmark_assignment.sha256 が根に無いか 0 バイト（アプリは手跡を出さない）" ;;
    big) ng "${label}: handmark_assignment.sha256 が 64 KiB を超える（アプリは読まない）" ;;
    format) ng "${label}: handmark_assignment.sha256 の最初の語が 64 桁の 16 進でない" ;;
    mismatch) ng "${label}: 表の SHA-256 が handmark_assignment.sha256 と合わない（表 $(fact_ "${df_}" HM_TABLE_SHA)・取り違えか書き換えを疑う）" ;;
    skip) : ;;
    *) ng "${label}: 表の SHA-256 を判定できなかった" ;;
  esac
done
# 渡した配布物の全体で両 OS を見たか（片方だけで「配ってよい」を出さない・/cross-review LOW）。
case "${OS_ONLY}" in
  windows) [ "${seen_win}" = 1 ] && ok "Windows の配布物を検査した（--os-only windows）" || ng "Windows の配布物が無い（--os-only windows）" ;;
  macos)   [ "${seen_mac}" = 1 ] && ok "macOS の配布物を検査した（--os-only macos）" || ng "macOS の配布物が無い（--os-only macos）" ;;
  *)
    if [ "${seen_win}" = 1 ] && [ "${seen_mac}" = 1 ]; then
      ok "Windows と macOS の両方の配布物を検査した"
    else
      ng "Windows と macOS の両方の配布物を渡していない（片方だけを配るなら --os-only windows|macos）"
    fi ;;
esac
}

# =============================================================================
# selftest — 門自身が空回りしていないかを測る（本物のリポジトリは 1 バイトも変えない）
# =============================================================================
selftest () {
  local repo fix sp sf
  repo="$(pwd)"
  fix="$(mktemp -d)"
  trap 'rm -rf "${fix:?}"' RETURN
  trap 'rm -rf "${fix:?}"; exit 130' INT
  trap 'rm -rf "${fix:?}"; exit 143' TERM
  sp=0; sf=0
  local self_body w_dir m_dir
  self_body="$(printf '%s%s' 'audience=' 'self')"
  w_dir="$fix/dist/S1_実施用_Windows"
  m_dir="$fix/dist/S1_実施用_macOS"

  # 手跡の表の名前（実行時に連結する）と、表と .sha256 を置く関数（アプリの道具と同じ「<hex>  <名前>」の形）。
  local hm_t hm_s
  hm_t="$(printf '%s%s' 'handmark_assignment' '.json')"
  hm_s="$(printf '%s%s' 'handmark_assignment' '.sha256')"
  hm_table_ () {
    printf '{"version":1,"s1_start_day":20400,"early_days":7,"late_start_day":20407,"days":[true,false]}\n' > "$1/${hm_t}"
    python3 - "$1/${hm_t}" "$1/${hm_s}" <<'PY2'
import hashlib, os, sys
h = hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest()
open(sys.argv[2], "w").write("%s  %s\n" % (h, os.path.basename(sys.argv[1])))
PY2
  }
  make_dist_ () {
    rm -rf "${fix:?}/dist"
    mkdir -p "${w_dir}" "${m_dir}/gse-next.app/Contents/MacOS"
    for x in "${w_dir}" "${m_dir}"; do
      : > "$x/o1.mode"
      printf '%s\n' "${self_body}" > "$x/s1.mode"
    done
    printf 'MZ..%s..%s..%s..%s..\n' 's1.mode' 'GSE_S1_MODE' "${hm_t}" "${hm_s}" > "${w_dir}/gse-next.exe"
    printf 'x\n' > "${w_dir}/gse-submit.exe"; printf 'k\n' > "${w_dir}/pubkey.txt"
    printf '{}\n' > "${w_dir}/g1-submit.json"; printf '{}\n' > "${m_dir}/g1-submit.json"
    printf 'x\n' > "${m_dir}/gse-next.app/Contents/MacOS/gse-submit"
    mkdir -p "${m_dir}/gse-next.app/Contents/Resources/resources"
    printf 'k\n' > "${m_dir}/gse-next.app/Contents/Resources/resources/pubkey.txt"
    cp "$repo/${SETUP_MAC}" "${m_dir}/"
    printf '%s\n' 'v9.9.9' > "${w_dir}/s1-release-tag.txt"; printf '%s\n' 'v9.9.9' > "${m_dir}/s1-release-tag.txt"
    printf 'MACHO..%s..%s..%s..%s..\n' 's1.mode' 'GSE_S1_MODE' "${hm_t}" "${hm_s}" > "${m_dir}/gse-next.app/Contents/MacOS/gse-next"
    hm_table_ "${w_dir}"; hm_table_ "${m_dir}"
    printf 'README %s %s\n' 's1.mode' "${hm_t}" > "${w_dir}/README_先に読む.txt"; cp "${w_dir}/README_先に読む.txt" "${m_dir}/"
    cp "$repo/${LAUNCHER}" "${w_dir}/GSE_起動.bat"
    ( cd "$fix/dist" && python3 -c "
import os, sys, zipfile
with zipfile.ZipFile('win.zip', 'w') as z:
    for d, _, fs in os.walk('S1_実施用_Windows'):
        for f in fs: z.write(os.path.join(d, f))
" )
  }
  build () {
    rm -rf "${fix:?}/w"
    mkdir -p "$fix/w/scripts" "$fix/w/${EXP}" "$fix/w/src-tauri/src"
    cp "${SCRIPT_PATH}" "$fix/w/scripts/gate.sh"
    cp "$repo/${BUILD}" "$repo/${BUILD_G1}" "$repo/${LAUNCHER}" "$repo/${SETUP_MAC}" "$fix/w/${EXP}/"
    printf 'pub const MARKER_FILE_NAME: &str = "s1.mode";\n' > "$fix/w/src-tauri/src/s1.rs"
    printf '// driver\n' > "$fix/w/src-tauri/src/s1_driver.rs"
    printf 'pub const S1_PROBE_CONSENT_VERSION: &str = "s1-n3-9";\n' > "$fix/w/src-tauri/src/submission.rs"
    printf '// handmark store\n' > "$fix/w/src-tauri/src/handmark_store.rs"
    printf '// handmark driver\n' > "$fix/w/src-tauri/src/handmark_driver.rs"
    git -C "$fix/w" init -q -b main 2>/dev/null || { git -C "$fix/w" init -q; git -C "$fix/w" checkout -q -b main; }
    commit_ "selftest"
    git -C "$fix/w" tag v9.9.9 > /dev/null 2>&1
    # リモートの main と比べる検査のために、手元の bare の origin を置く。
    rm -rf "${fix:?}/origin.git" "${fix:?}/other"
    git clone -q --bare "$fix/w" "$fix/origin.git" 2>/dev/null
    git -C "$fix/w" remote add origin "$fix/origin.git"
    git -C "$fix/w" fetch -q origin 2>/dev/null
    make_dist_
    # 送り先の基準（make_dist_ の g1-submit.json と同じ中身）
    printf '{}\n' > "$fix/o1ref.json"
    ARGS=(--audience self --dist "${w_dir}" --dist "${m_dir}" --dist "$fix/dist/win.zip")
  }
  commit_ () {
    git -C "$fix/w" add -A > /dev/null 2>&1
    git -C "$fix/w" -c user.email=s@e -c user.name=s commit -qm "$1" > /dev/null 2>&1
  }
  # ★ 送り先の基準は、場合分けが ARGS を作り直しても付ける（REF_OFF=1 の対照だけ付けない・2026-12-09）
  gate_args_ () {
    GA=("${ARGS[@]}")
    case " ${ARGS[*]} " in *" --o1-ref "*) ;; *) [ "${REF_OFF:-0}" = 1 ] || GA+=(--o1-ref "$fix/o1ref.json") ;; esac
  }
  run_gate_ () { gate_args_; bash "$fix/w/scripts/gate.sh" "${GA[@]}" 2>&1; }
  expect_red () {
    local out; out=$(run_gate_)
    if printf '%s\n' "$out" | grep -E '^  ❌' | grep -q -- "$1"; then
      echo "  ✅ 壊すと赤になる: $2"; sp=$((sp+1))
    else
      echo "  ❌ 壊しても緑のまま: $2"; sf=$((sf+1))
    fi
  }
  expect_green () {
    local out; out=$(run_gate_)
    if printf '%s\n' "$out" | grep -E '^  ✅' | grep -q -- "$1"; then
      echo "  ✅ 満たすと緑になる: $2"; sp=$((sp+1))
    else
      echo "  ❌ 満たしても赤のまま: $2"; sf=$((sf+1))
    fi
  }
  expect_rc () {
    local rc
    gate_args_; bash "$fix/w/scripts/gate.sh" "${GA[@]}" > /dev/null 2>&1; rc=$?
    if [ "$rc" -eq "$1" ]; then
      echo "  ✅ 終了コード ${1}: $2"; sp=$((sp+1))
    else
      echo "  ❌ 終了コードが ${rc}（期待 ${1}）: $2"; sf=$((sf+1))
    fi
  }
  # .bat に行を足す（CRLF のまま）。
  bat_add_ () { printf '%s\r\n' "$2" >> "$1"; }
  local dp_line bat
  dp_line="$(printf 'set %s=1' "${DP_WORD}")"
  bat="$fix/w/${LAUNCHER}"

  echo "=== selftest 0: 基準（本人用の正しい配布物）は全部緑 ==="
  build; expect_rc 0 "本人用の配布物 3 件（フォルダ 2・zip 1）"
  build; ARGS=(--audience bogus --dist "${w_dir}"); expect_rc 2 "知らない audience"
  build; ARGS=(--audience self); expect_rc 2 "--dist が無い"
  build; ARGS=(--audience self --dist "${w_dir}" --bogus); expect_rc 2 "知らない引数"

  echo
  echo "=== selftest 1: 組み立てと launcher ==="
  build; sed -i.bak 's|> "$W/s1.mode"|> "$W/s1x.mode"|' "$fix/w/${BUILD}"
  expect_red "両方に書いていない" "Windows 側の印の書き出しを消す"
  build; printf '\n: > "$M/s1''.mode"\n' >> "$fix/w/${BUILD}"
  expect_red "分岐の外で s1.mode" "段 1 の分岐の外の書き出し"
  build; printf '\n# : > "$M/s1''.mode"\n' >> "$fix/w/${BUILD}"
  expect_green "両方に段 1 の分岐で書く" "コメントの中の書き出しは数えない"
  build; sed -i.bak 's|launch-s1-windows.bat|launch-o1-windows.bat|' "$fix/w/${BUILD}"
  expect_red "段 1 の launcher（launch-s1-windows.bat）を入れていない" "段 1 に O1 の launcher を入れる"
  build; printf '\n: > "$M/eh3''.mode"\n' >> "$fix/w/${BUILD_G1}"
  expect_red "eh3.mode を書く" "G1 の組み立てに eh3.mode の書き出し"
  build; bat_add_ "$bat" "${dp_line}"
  expect_red "launcher がプローブを止める環境変数を付けている" "launcher に環境変数"
  build; bat_add_ "$bat" "rem ${dp_line}"
  expect_green "launcher はプローブを止める環境変数を付けない" "launcher のコメントの中の環境変数は数えない"
  build; tail -c +4 "$repo/${LAUNCHER}" > "$bat"
  expect_red "BOM ＋ 全行 CRLF でない" "launcher の BOM を外す"
  build; printf 'echo x\n' >> "$bat"
  expect_red "BOM ＋ 全行 CRLF でない" "launcher の 1 行だけ LF"
  build; python3 - "$bat" <<'PY'
import sys
p = sys.argv[1]; b = open(p, "rb").read()
b = b.replace(b"chcp 65001 > nul\r\n", b"", 1) + b"chcp 65001 > nul\r\n"
open(p, "wb").write(b)
PY
  expect_red "chcp 65001 が日本語の行より後" "chcp を末尾へ動かす"
  build; python3 - "$bat" <<'PY'
import sys
p = sys.argv[1]; b = open(p, "rb").read()
b = b.replace(b'if exist "%~dp0eh3.mode"', b'if exist "%~dp0eh3x.mode"')
open(p, "wb").write(b)
PY
  expect_red "eh3.mode の同居を確かめていない" "launcher の eh3.mode の中断を外す"
  build; rm -f "$bat"; expect_red "段 1 の launcher が無い" "launcher ごと消す"

  echo
  echo "=== selftest 2: リリースタグ ==="
  build; git -C "$fix/w" tag -d v9.9.9 > /dev/null 2>&1
  expect_red "リリースタグが 1 つも無い" "タグが無い"
  build; git -C "$fix/w" tag -d v9.9.9 > /dev/null 2>&1
  git -C "$fix/w" rm -q src-tauri/src/s1_driver.rs; commit_ "no driver"; git -C "$fix/w" tag v9.9.8 > /dev/null 2>&1
  expect_red "リリースタグが 1 つも無い" "s1_driver.rs を含まないタグは数えない（タグの新しさで代用しない）"
  build; printf '// later\n' >> "$fix/w/src-tauri/src/s1.rs"; commit_ "later"
  expect_red "は古い" "タグの後に src-tauri/src が動く"
  build; mkdir -p "$fix/w/docs"; printf 'x\n' > "$fix/w/docs/x.md"; commit_ "docs only"
  expect_green "その後に配布物のコードの変更なし" "タグの後に docs だけが動いても緑"

  echo
  echo "=== selftest 3: 同意 ==="
  local cons approved
  cons="$fix/consent.md"
  approved="$(printf '<!-- s1-esm-consent: %s -->' 'approved')"
  build; ARGS=(--audience self --consent "$cons" --dist "${w_dir}" --os-only windows)
  expect_red "本人用に --consent" "本人用に同意文書を渡す（取り違え）"
  build; sed -i.bak "s/^${self_body}\$/audience=participants/" "${w_dir}/s1.mode"
  ARGS=(--audience participants --dist "${w_dir}" --os-only windows)
  expect_red "--consent で渡していない" "参加者向けに同意文書が無い"
  build; sed -i.bak "s/^${self_body}\$/audience=participants/" "${w_dir}/s1.mode"
  printf '# 同意\n説明: 承認したら %s を入れる\n' "${approved}" > "$cons"
  ARGS=(--audience participants --consent "$cons" --dist "${w_dir}" --os-only windows)
  expect_red "承認の印（行頭の" "印が説明文の中にあるだけ（行頭でない）"
  build; sed -i.bak "s/^${self_body}\$/audience=participants/" "${w_dir}/s1.mode"
  printf '# 同意\n%s\n| 同意の版 | `s1-n3-9` |\n連絡先: （実施前に記入）\n' "${approved}" > "$cons"
  ARGS=(--audience participants --consent "$cons" --dist "${w_dir}" --os-only windows)
  expect_green "研究者に承認されている" "行頭の承認の印"
  expect_red "未記入の欄" "未記入の欄が残る"
  build; sed -i.bak "s/^${self_body}\$/audience=participants/" "${w_dir}/s1.mode"
  printf '# 同意\n%s\n| 同意の版 | `s1-n3-9` |\n' "${approved}" > "$cons"
  ARGS=(--audience participants --consent "$cons" --dist "${w_dir}" --os-only windows)
  expect_green "版と配る版の S1_PROBE_CONSENT_VERSION が一致" "同意の版が一致"
  expect_rc 0 "承認済みの同意と参加者向けの配布物は全部緑"
  build; sed -i.bak "s/^${self_body}\$/audience=participants/" "${w_dir}/s1.mode"
  printf '# 同意\n%s\n| 同意の版 | `s1-self-trial-1` |\n' "${approved}" > "$cons"
  ARGS=(--audience participants --consent "$cons" --dist "${w_dir}" --os-only windows)
  expect_red "S1_PROBE_CONSENT_VERSION s1-n3-9 が違う" "同意文書の版と配る版の定数が違う（条件 18）"
  build; sed -i.bak "s/^${self_body}\$/audience=participants/" "${w_dir}/s1.mode"
  printf '# 同意\n%s\n' "${approved}" > "$cons"
  ARGS=(--audience participants --consent "$cons" --dist "${w_dir}" --os-only windows)
  expect_red "同意の版（| 同意の版" "同意文書に版の行が無い"
  build; sed -i.bak "s/^${self_body}\$/audience=participants/" "${w_dir}/s1.mode"
  printf 'pub const S1_PROBE_CONSENT_VERSION: &str = "s1-self-trial-1";\n' > "$fix/w/src-tauri/src/submission.rs"
  printf '# 同意\n%s\n| 同意の版 | `s1-self-trial-1` |\n' "${approved}" > "$cons"
  ARGS=(--audience participants --consent "$cons" --dist "${w_dir}" --os-only windows)
  expect_red "本人の版（s1-self-trial-1）のまま" "文書もソースも本人の版（参加者向け）"

  echo
  echo "=== selftest 4: 配布物 ==="
  build; rm -f "${w_dir}/s1.mode"; expect_red "s1.mode が無い" "s1.mode を消す"
  build; rm -f "${m_dir}/o1.mode"; expect_red "o1.mode が無い" "macOS の o1.mode を消す"
  build; : > "${w_dir}/g1.mode"; expect_red "g1.mode が混ざっている" "g1.mode を足す"
  build; : > "${m_dir}/eh3.mode"; expect_red "eh3.mode が混ざっている" "eh3.mode を足す"
  build; : > "${w_dir}/s1.mode"; expect_red "s1.mode の中身が" "s1.mode を 0 バイトにする"
  build; ARGS=(--audience participants --consent "$cons" --dist "${w_dir}" --os-only windows)
  printf '%s\n' "${approved}" > "$cons"
  expect_red "本人用の配布物（audience=self）を他の参加者向け" "本人用の配布物を参加者向けの門に通す（計画の判断 5）"
  # 3 名向けの README（2026-12-07）: ドラフトの印が残る・README が無いと赤、本人用には当てない。
  draft_word="$(printf '%s%s' '【ドラフト・' '未承認】')"
  build; sed -i.bak "s/^${self_body}\$/audience=participants/" "${w_dir}/s1.mode"
  printf '%s\nREADME\n' "${draft_word}" > "${w_dir}/README_先に読む.txt"
  printf '# 同意\n%s\n| 同意の版 | `s1-n3-9` |\n' "${approved}" > "$cons"
  ARGS=(--audience participants --consent "$cons" --dist "${w_dir}" --os-only windows)
  expect_red "README がドラフト（未承認）のまま" "参加者向けの README にドラフトの印"
  build; sed -i.bak "s/^${self_body}\$/audience=participants/" "${w_dir}/s1.mode"
  rm -f "${w_dir}/README_先に読む.txt"
  ARGS=(--audience participants --consent "$cons" --dist "${w_dir}" --os-only windows)
  expect_red "根に README_先に読む.txt が無い" "参加者向けの配布物から README を消す"
  build; sed -i.bak "s/^${self_body}\$/audience=participants/" "${w_dir}/s1.mode"
  ARGS=(--audience participants --consent "$cons" --dist "${w_dir}" --os-only windows)
  expect_green "README はドラフトの印が無い" "参加者向けの README が承認済み"
  expect_green "README が段 1 のもの" "参加者向けの README に段 1 の語"
  build; sed -i.bak "s/^${self_body}\$/audience=participants/" "${w_dir}/s1.mode"
  printf 'O1 README\n' > "${w_dir}/README_先に読む.txt"
  ARGS=(--audience participants --consent "$cons" --dist "${w_dir}" --os-only windows)
  expect_red "README が段 1 のものでない" "参加者向けに O1 の README を入れる"
  build; printf '%s\nREADME\n' "${draft_word}" > "${w_dir}/README_先に読む.txt"
  ARGS=(--audience self --dist "${w_dir}" --os-only windows)
  expect_rc 0 "本人用にはドラフトの README の検査を当てない"
  build; bat_add_ "${w_dir}/GSE_起動.bat" "${dp_line}"
  expect_red "launcher がプローブを止める環境変数を付けている:" "配布物の launcher に環境変数"
  build; rm -f "${w_dir}/GSE_起動.bat"; expect_red "launcher（.bat）が無い" "Windows の配布物から launcher を消す"
  build; printf 'MZ..%s..\n' 's1.mode' > "${w_dir}/gse-next.exe"
  expect_red "実体が段 1 を知らない" "gse-next.exe に GSE_S1_MODE が無い"
  build; rm -rf "${m_dir}/gse-next.app"; expect_red "gse-next の実体が無い" "macOS の .app を消す"
  build; ( cd "$fix/dist" && python3 -c "
import zipfile
src = zipfile.ZipFile('win.zip')
with zipfile.ZipFile('win2.zip', 'w') as z:
    for n in src.namelist():
        if not n.endswith('/eh3.mode'):
            z.writestr(n, src.read(n))
    z.writestr('S1_実施用_Windows/eh3.mode', b'')
" && mv win2.zip win.zip )
  expect_red "win.zip: eh3.mode が混ざっている" "zip の中の eh3.mode も見る"
  build; ARGS=(--audience self --dist "$fix/dist/none.zip"); expect_red "配布物が無い" "無いパス"
  build; printf 'not a zip\n' > "$fix/dist/bad.zip"; ARGS=(--audience self --dist "$fix/dist/bad.zip")
  expect_red "フォルダでも zip でもない" "壊れた zip"

  echo
  echo "=== selftest 5: 点検の指摘（2026-11-07）の対照 ==="
  # 途中で読めないメンバーがあっても緑に倒れない（両者一致の HIGH・chmod 000 で再現された）。
  build; chmod 000 "${w_dir}/gse-next.exe"; ARGS=(--audience self --dist "${w_dir}" --os-only windows)
  expect_red "最後まで走らなかった" "読めない gse-next.exe（フォルダ）"
  chmod 644 "${w_dir}/gse-next.exe"
  build; ( cd "$fix/dist" && python3 -c "
import zipfile
b = bytearray(open('win.zip', 'rb').read())
z = zipfile.ZipFile('win.zip')
i = z.getinfo('S1_実施用_Windows/gse-next.exe')
off = i.header_offset + 30 + len(i.filename.encode()) + len(i.extra)
b[off] ^= 0xff
open('win.zip', 'wb').write(bytes(b))
" ); ARGS=(--audience self --dist "$fix/dist/win.zip" --os-only windows)
  expect_red "最後まで走らなかった" "CRC の壊れた gse-next.exe（zip）"
  # Windows の環境変数は大文字小文字を区別しない（両者一致）。
  local dp_lower
  dp_lower="$(printf 'set %s=1' "$(printf '%s' "${DP_WORD}" | tr 'A-Z' 'a-z')")"
  build; bat_add_ "$bat" "${dp_lower}"
  expect_red "launcher がプローブを止める環境変数を付けている" "launcher に小文字の環境変数"
  build; bat_add_ "${w_dir}/GSE_起動.bat" "${dp_lower}"
  expect_red "launcher がプローブを止める環境変数を付けている:" "配布物の launcher に小文字の環境変数"
  build; mkdir -p "${w_dir}/tools"; printf '%s\r\n' "${dp_line}" > "${w_dir}/tools/x.cmd"
  expect_red "launcher がプローブを止める環境変数を付けている:" "下の階層の .cmd も見る"
  # 印の名前の大文字小文字と階層（security HIGH・MEDIUM）。
  build; : > "${m_dir}/EH3.mode"; expect_red "大文字を含む名前の印" "EH3.mode（大文字）"
  build; : > "${m_dir}/gse-next.app/Contents/eh3.mode"; expect_red "根以外の階層" ".app の中の eh3.mode"
  build; ln -s "${w_dir}/s1.mode" "${w_dir}/link.txt"; expect_red "名前に異常がある" "シンボリックリンク"
  build; ( cd "$fix/dist" && python3 -c "
import zipfile, warnings
warnings.simplefilter('ignore')
with zipfile.ZipFile('win.zip', 'a') as z:
    z.writestr('S1_実施用_Windows/s1.mode', b'audience=participants')
" ); ARGS=(--audience self --dist "$fix/dist/win.zip" --os-only windows)
  expect_red "名前に異常がある" "zip の中の同名の s1.mode（見る中身と配る中身がずれうる）"
  build; ( cd "$fix/dist" && python3 -c "
import zipfile
with zipfile.ZipFile('win.zip', 'a') as z:
    z.writestr('S1_実施用_Windows/../evil.txt', b'x')
" ); ARGS=(--audience self --dist "$fix/dist/win.zip" --os-only windows)
  expect_red "名前に異常がある" "zip の中の .. を含む名前"
  build; ( cd "$fix/dist" && python3 -c "
import zipfile
with zipfile.ZipFile('win.zip', 'a') as z:
    z.writestr('__MACOSX/S1_実施用_Windows/._s1.mode', b'x')
" ); ARGS=(--audience self --dist "$fix/dist/win.zip" --os-only windows)
  expect_rc 0 "zip の __MACOSX/ は無視する"
  # 組み立ての書き出しの形（LOW・両者）。
  build; printf '\n%s; : > "$M/s1''.mode"\n' '[ "$MODE" = s1 ] && true' >> "$fix/w/${BUILD}"
  expect_red "分岐の外で s1.mode" "分岐の形の後ろに書き出しを続けた行"
  build; printf '\n: > "${W}/s1''.mode"\n' >> "$fix/w/${BUILD}"
  expect_red "分岐の外で s1.mode" "\${W} の形の書き出し"
  # 同意の印はフェンスの外にちょうど 1 回（security MEDIUM）。
  build; sed -i.bak "s/^${self_body}\$/audience=participants/" "${w_dir}/s1.mode"
  printf '# 同意\n```\n%s\n```\n' "${approved}" > "$cons"
  ARGS=(--audience participants --consent "$cons" --dist "${w_dir}" --os-only windows)
  expect_red "承認の印（行頭の" "印がコードのフェンスの中にあるだけ"
  printf '# 同意\n%s\n%s\n' "${approved}" "${approved}" > "$cons"
  expect_red "承認の印が 2 回" "印が 2 回ある"
  # タグの後に依存の固定（package-lock.json）が動いても古いとみなす（security LOW）。
  build; printf '{}\n' > "$fix/w/package-lock.json"; commit_ "lock"
  expect_red "は古い" "タグの後に package-lock.json が動く"

  echo
  echo "=== selftest 6: /cross-review（Claude ∥ Codex）の対照 ==="
  build; rm -f "${w_dir}/pubkey.txt"; expect_red "自動送信に要るファイルが無い: pubkey.txt" "Windows の pubkey.txt を消す"
  build; rm -f "${m_dir}/g1-submit.json"; expect_red "自動送信に要るファイルが無い: g1-submit.json" "macOS の g1-submit.json を消す"
  build; rm -f "${m_dir}/gse-next.app/Contents/MacOS/gse-submit"; expect_red "自動送信に要るファイルが無い: gse-next.app" "macOS の gse-submit を消す"
  build; : > "${w_dir}/GSE_起動.bat"; expect_red "launcher が repo の段 1 の launcher と一致しない" "配布物の launcher を空にする"
  build; ( cd "$fix/dist" && python3 -c "
import zipfile
zi = zipfile.ZipInfo('S1_実施用_Windows/link')
zi.external_attr = (0o120777) << 16
with zipfile.ZipFile('win.zip', 'a') as z:
    z.writestr(zi, 's1.mode')
" ); ARGS=(--audience self --dist "$fix/dist/win.zip" --os-only windows)
  expect_red "名前に異常がある" "zip の中のシンボリックリンク"
  build; ARGS=(--audience self --dist "$fix/dist/S1_実施用_Windows"); expect_red "両方の配布物を渡していない" "Windows だけを渡す"
  build; ARGS=(--audience self --dist "${w_dir}" --os-only windows); expect_rc 0 "Windows だけを --os-only windows で渡す"
  build; ARGS=(--audience self --dist "${w_dir}" --os-only macos); expect_red "macOS の配布物が無い" "--os-only macos に Windows だけ"
  build; ARGS=(--audience self --dist "${w_dir}" --os-only linux); expect_rc 2 "知らない --os-only"
  build; printf '%s\n' "  o1)" "    WIN_LAUNCHER_SRC=\"\$HERE/launch-s1-windows.bat\"" "    ;;" >> "$fix/w/${BUILD}"
  expect_red "段 1 の launcher（launch-s1-windows.bat）を入れていない" "o1 の枝に段 1 の launcher"
  build; printf 'x\n' > "$fix/w/vite.config.ts"; commit_ "vite"
  expect_red "は古い" "タグの後に vite.config.ts が動く"
  build; git -C "$fix/w" tag -d v9.9.9 > /dev/null 2>&1; git -C "$fix/w" tag zz-s1-not-release > /dev/null 2>&1
  expect_red "リリースタグが 1 つも無い" "v で始まらないタグは数えない"
  build; git -C "$fix/w" checkout -q -b side; printf '// side\n' >> "$fix/w/src-tauri/src/s1.rs"; commit_ "side"
  git -C "$fix/w" tag v9.9.10 > /dev/null 2>&1; git -C "$fix/w" checkout -q main
  expect_green "リリースタグがある（v9.9.9）" "今の枝に入っていない新しいタグは飛ばし、祖先のタグを選ぶ"
  git -C "$fix/w" tag -d v9.9.9 > /dev/null 2>&1
  expect_red "の祖先であるリリースタグが 1 つも無い" "今の枝に入っていないタグしか無い"
  # 2026-12-07: 比べる先は今の枝（判断 5）。枝から配る版のタグを選べること・枝の外し方の赤。
  build; git -C "$fix/w" checkout -q -b side; printf '// side\n' >> "$fix/w/src-tauri/src/s1.rs"; commit_ "side"
  git -C "$fix/w" tag v9.9.10 > /dev/null 2>&1; git -C "$fix/w" push -q origin side v9.9.10 2>/dev/null; git -C "$fix/w" fetch -q origin 2>/dev/null
  expect_green "リリースタグがある（v9.9.10）" "main に入っていない枝から回すと、その枝のタグを選ぶ"
  expect_green "手元の origin/side はリモートの side と同じ" "枝の origin と比べる"
  printf '// local\n' >> "$fix/w/src-tauri/src/s1.rs"; commit_ "local only"
  expect_red "は古い" "枝のタグの後に手元だけでコードが動く（push 前）"
  # 手元だけで切ったタグ（push していないコミットの上）は選ばない（/cross-review MEDIUM）。
  git -C "$fix/w" tag v9.9.11 > /dev/null 2>&1
  expect_red "は古い" "push していないコミットの上の手元だけのタグを選ばない（v9.9.10 を選び古いと出る）"
  # 枝のリモート側だけが進む（main だけで確かめていた対の 2 件・/cross-review 両者一致）。
  build; git -C "$fix/w" checkout -q -b side; git -C "$fix/w" push -q origin side 2>/dev/null; git -C "$fix/w" fetch -q origin 2>/dev/null
  git clone -q -b side "$fix/origin.git" "$fix/other" 2>/dev/null
  printf '// remote side\n' >> "$fix/other/src-tauri/src/s1.rs"
  git -C "$fix/other" add -A > /dev/null 2>&1
  git -C "$fix/other" -c user.email=s@e -c user.name=s commit -qm remote-side > /dev/null 2>&1
  git -C "$fix/other" push -q origin side 2>/dev/null
  expect_red "リモートの side と違う" "リモートの枝が進んでいるのに fetch していない"
  git -C "$fix/w" fetch -q origin 2>/dev/null
  expect_red "は古い" "fetch すると、リモートの枝の変更で古いとわかる"
  # 同じコミットを指さないタグ（リモートのタグが別のコミット）は選ばない。
  build; git -C "$fix/w" tag -f v9.9.9 HEAD > /dev/null 2>&1; printf '// moved\n' >> "$fix/w/src-tauri/src/s1.rs"; commit_ "moved"
  git -C "$fix/w" push -q origin main 2>/dev/null; git -C "$fix/w" fetch -q origin 2>/dev/null; git -C "$fix/w" tag -f v9.9.9 HEAD > /dev/null 2>&1
  expect_red "の祖先であるリリースタグが 1 つも無い" "手元のタグがリモートのタグと別のコミットを指す"
  build; git -C "$fix/w" checkout -q -b unpushed
  expect_red "リモートの unpushed を読めない" "枝をリモートに push していない"
  build; git -C "$fix/w" checkout -q --detach
  expect_red "切り離された HEAD" "HEAD が枝に付いていない"
  build; sed -i.bak "s/^${self_body}\$/audience=participants/" "${w_dir}/s1.mode"
  printf '# 同意\n~~~\n%s\n~~~\n' "${approved}" > "$cons"
  ARGS=(--audience participants --consent "$cons" --dist "${w_dir}" --os-only windows)
  expect_red "承認の印（行頭の" "印が ~~~ のフェンスの中にあるだけ"

  echo
  echo "=== selftest 7: /cross-review 2 巡目の対照 ==="
  build; git clone -q "$fix/origin.git" "$fix/other" 2>/dev/null
  printf '// remote\n' >> "$fix/other/src-tauri/src/s1.rs"
  git -C "$fix/other" add -A > /dev/null 2>&1
  git -C "$fix/other" -c user.email=s@e -c user.name=s commit -qm remote > /dev/null 2>&1
  git -C "$fix/other" push -q origin main 2>/dev/null
  expect_red "リモートの main と違う" "リモートの main が進んでいるのに fetch していない"
  git -C "$fix/w" fetch -q origin 2>/dev/null
  expect_red "は古い" "fetch すると、リモートの main の変更で古いとわかる"
  build; git -C "$fix/w" remote remove origin; expect_red "origin が無い" "origin が無い"
  build; git -C "$fix/w" remote set-url origin "$fix/nowhere.git"; expect_red "リモートの main を読めない" "リモートを読めない"
  build; printf '%s\n' 'v9.9.8' > "${w_dir}/s1-release-tag.txt"; ARGS=(--audience self --dist "${w_dir}" --os-only windows)
  expect_red "s1-release-tag.txt が v9.9.9 でない" "配布物のタグの記録が古い"
  build; rm -f "${m_dir}/s1-release-tag.txt"; expect_red "s1-release-tag.txt が v9.9.9 でない" "配布物にタグの記録が無い"
  build; : > "${w_dir}/pubkey.txt"; expect_red "自動送信に要るファイルが無い: pubkey.txt" "0 バイトの pubkey.txt"
  build; rm -f "${m_dir}/gse-next.app/Contents/Resources/resources/pubkey.txt"
  expect_red "自動送信に要るファイルが無い: gse-next.app/contents/resources" "macOS の .app の中の鍵を消す"
  build; printf 'x\n' > "${w_dir}/run.ps1"; expect_red "迂回しうる入口" "根の .ps1"
  build; printf '\n# x\n' >> "${m_dir}/初回セットアップ_mac.sh"; expect_red "初回セットアップが無いか" "セットアップを書き換える"
  build; rm -f "${m_dir}/初回セットアップ_mac.sh"; expect_red "初回セットアップが無いか" "セットアップを消す"
  build; ln -s "${w_dir}/s1.mode" "${w_dir}/$(printf 'a\nHAS_EH3=0\nb')"; : > "${w_dir}/eh3.mode"
  ARGS=(--audience self --dist "${w_dir}" --os-only windows)
  expect_red "名前に異常がある" "改行を含む名前で出力の行を偽る"
  expect_red "eh3.mode が混ざっている" "偽の行があっても本物の eh3.mode を見逃さない"
  build; printf '\n: > "$M"/s1''.mode\n' >> "$fix/w/${BUILD}"
  expect_red "分岐の外で s1.mode" "引用が / の前で閉じる書き出し"
  # ditto の zip の形（UTF-8 の印なし・名前は NFD）でも読める（実物の O1 の zip で誤って赤になった）。
  build; ( cd "$fix/dist" && python3 -c "
import os, unicodedata, zipfile
with zipfile.ZipFile('mac.zip', 'w') as z:
    for d, _, fs in os.walk('S1_実施用_macOS'):
        for f in fs:
            full = os.path.join(d, f)
            z.write(full, unicodedata.normalize('NFD', full))
b = bytearray(open('mac.zip', 'rb').read())
for sig, off in ((b'PK\x03\x04', 6), (b'PK\x01\x02', 8)):
    i = b.find(sig)
    while i >= 0:
        b[i + off] &= 0xF7
        i = b.find(sig, i + 4)
open('mac.zip', 'wb').write(bytes(b))
z = zipfile.ZipFile('mac.zip')
assert not any(i.flag_bits & 0x800 for i in z.infolist())
" ) && ARGS=(--audience self --dist "${w_dir}" --dist "$fix/dist/mac.zip")
  expect_rc 0 "UTF-8 の印の無い・NFD の名前の macOS の zip"

  echo
  echo "=== selftest 8: 手跡（ADR-051・2026-11-17）==="
  # 表を書き換えた後に .sha256 を合わせ直す（表の中身だけを壊す対照のため）。
  hm_fix_sha_ () {
    python3 - "$1/${hm_t}" "$1/${hm_s}" <<'PY2'
import hashlib, sys
h = hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest()
open(sys.argv[2], "w").write(h + "\n")
PY2
  }
  build; expect_green "手跡の割付の表（handmark_assignment.json）が根にあり" "基準の表は緑"
  expect_green "表の SHA-256 が handmark_assignment.sha256 と合う" "基準の .sha256 は緑"
  expect_green "リリースタグ v9.9.9 が手跡の実装" "基準のタグは手跡を含む"
  build; printf 'MZ..%s..%s..\n' 's1.mode' 'GSE_S1_MODE' > "${w_dir}/gse-next.exe"
  expect_red "gse-next.exe:handmark_assignment.json" "手跡の前の実体（Windows・v0.1.41 の形）"
  build; printf 'MACHO..%s..%s..%s..\n' 's1.mode' 'GSE_S1_MODE' "${hm_t}" > "${m_dir}/gse-next.app/Contents/MacOS/gse-next"
  expect_red "gse-next:handmark_assignment.sha256" "macOS の実体に .sha256 の名前だけ無い"
  build; rm -f "${m_dir}/${hm_t}"; expect_red "手跡の割付の表（handmark_assignment.json）が根に無い" "表を消す"
  build; : > "${m_dir}/${hm_t}"; expect_red "手跡の割付の表（handmark_assignment.json）が根に無いか 0 バイト" "0 バイトの表"
  build; rm -f "${w_dir}/${hm_s}"; ARGS=(--audience self --dist "${w_dir}" --os-only windows)
  expect_red "handmark_assignment.sha256 が根に無い" ".sha256 を消す"
  build; printf '{"version":1,"s1_start_day":20400,"early_days":7,"late_start_day":20407,"days":[false,false]}\n' > "${m_dir}/${hm_t}"
  expect_red "表の SHA-256 が handmark_assignment.sha256 と合わない" "表を書き換える（.sha256 はそのまま）"
  build; printf 'not-a-hash  x\n' > "${m_dir}/${hm_s}"
  expect_red "最初の語が 64 桁の 16 進でない" ".sha256 の形が違う"
  build; printf '{"version":\n' > "${m_dir}/${hm_t}"; hm_fix_sha_ "${m_dir}"
  expect_red "JSON として読めない" "壊れた JSON（SHA-256 は合う）"
  # 正しい 5 欄の表に BOM だけを前置する（欄の不足で赤になると原因を切り分けられない・2 巡目 Codex）。
  build; printf '\357\273\277{"version":1,"s1_start_day":20400,"early_days":7,"late_start_day":20407,"days":[]}\n' > "${m_dir}/${hm_t}"; hm_fix_sha_ "${m_dir}"
  expect_red "JSON として読めない" "BOM 付きの表（アプリの serde_json は読めない）"
  # アプリの表の形でない JSON（SHA-256 は合わせる・/cross-review 両者一致）。
  # NaN は挙動の確かめとして残す（型の検査で赤になる。parse_constant は働く場面が無いので使わない）。
  build; printf '{"version":1,"s1_start_day":20400,"early_days":7,"late_start_day":20407,"days":[NaN]}\n' > "${m_dir}/${hm_t}"; hm_fix_sha_ "${m_dir}"
  expect_red "表の形（5 つの欄と型）" "NaN を含む表"
  build; printf '{"version":0,"version":1,"s1_start_day":20400,"early_days":7,"late_start_day":20407,"days":[]}\n' > "${m_dir}/${hm_t}"; hm_fix_sha_ "${m_dir}"
  expect_red "表の形（5 つの欄と型）" "重複キーの表（serde は duplicate field）"
  build; printf '{"version":1,"s1_start_day":20400,"early_days":-0,"late_start_day":20407,"days":[]}\n' > "${m_dir}/${hm_t}"; hm_fix_sha_ "${m_dir}"
  expect_red "表の形（5 つの欄と型）" "整数欄の -0（serde は浮動小数として拒否）"
  build; printf '[1,2]\n' > "${m_dir}/${hm_t}"; hm_fix_sha_ "${m_dir}"
  expect_red "表の形（5 つの欄と型）" "配列の表"
  build; printf '{"version":1,"s1_start_day":20400,"early_days":7,"late_start_day":20407,"days":[],"x":1}\n' > "${m_dir}/${hm_t}"; hm_fix_sha_ "${m_dir}"
  expect_red "表の形（5 つの欄と型）" "余分な欄のある表（deny_unknown_fields）"
  build; printf '{"version":1,"s1_start_day":20400,"early_days":7,"late_start_day":20407,"days":[1]}\n' > "${m_dir}/${hm_t}"; hm_fix_sha_ "${m_dir}"
  expect_red "表の形（5 つの欄と型）" "days に bool でない値"
  build; python3 - "${m_dir}/${hm_t}" "${m_dir}/${hm_s}" <<'PY2'
import hashlib, sys
h = hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest()
open(sys.argv[2], "w").write(" " * 4032 + h + "x\n")
PY2
  expect_red "最初の語が 64 桁の 16 進でない" "4 KiB の境で切れる .sha256（全文を読む・/cross-review Codex）"
  build; python3 - "${m_dir}/${hm_t}" "${m_dir}/${hm_s}" <<'PY2'
import hashlib, sys
h = hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest()
open(sys.argv[2], "w").write(h + "\n" + " " * (64 * 1024))
PY2
  expect_red "sha256 が 64 KiB を超える" "64 KiB を超える .sha256"
  build; python3 - "${m_dir}/${hm_t}" <<'PY2'
import sys
open(sys.argv[1], "w").write('{"version":1,"s1_start_day":20400,"early_days":7,"late_start_day":20407,"days":[' + ",".join(["true"] * 20000) + ']}\n')
PY2
  hm_fix_sha_ "${m_dir}"; expect_red "表が 64 KiB を超える" "64 KiB を超える表"
  # アプリと同じ読み方: BOM を落とした最初の語・大文字の 16 進も受ける。
  build; python3 - "${m_dir}/${hm_t}" "${m_dir}/${hm_s}" <<'PY2'
import hashlib, sys
h = hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest().upper()
open(sys.argv[2], "wb").write(b"\xef\xbb\xbf" + h.encode() + b"\n")
PY2
  expect_green "表の SHA-256 が handmark_assignment.sha256 と合う" "BOM 付き・大文字の .sha256（アプリは受ける）"
  build; ( cd "$fix/dist" && python3 - "${hm_t}" "${hm_s}" <<'PY2'
import sys, zipfile
src = zipfile.ZipFile('win.zip')
with zipfile.ZipFile('win2.zip', 'w') as z:
    for n in src.namelist():
        if not n.endswith(('/' + sys.argv[1], '/' + sys.argv[2])):
            z.writestr(n, src.read(n))
PY2
  mv win2.zip win.zip ); ARGS=(--audience self --dist "$fix/dist/win.zip" --os-only windows)
  expect_red "win.zip: 手跡の割付の表（handmark_assignment.json）が根に無い" "表の無い共通の zip"
  build; ARGS=(--audience self --dist "$fix/dist/win.zip" --os-only windows)
  expect_rc 0 "表を入れた zip は通る"
  build; mkdir -p "${w_dir}/sub"; mv "${w_dir}/${hm_t}" "${w_dir}/sub/"; ARGS=(--audience self --dist "${w_dir}" --os-only windows)
  expect_red "根に無い" "下の階層の表は数えない（アプリは s1.mode の隣だけを読む）"
  build; git -C "$fix/w" tag -d v9.9.9 > /dev/null 2>&1
  git -C "$fix/w" rm -q src-tauri/src/handmark_driver.rs; commit_ "no handmark"; git -C "$fix/w" tag v9.9.9 > /dev/null 2>&1
  git -C "$fix/w" push -q -f origin main v9.9.9 2>/dev/null; git -C "$fix/w" fetch -q origin 2>/dev/null
  expect_red "手跡の実装（handmark_store.rs・handmark_driver.rs）を含まない" "手跡の無いタグ"
  echo
  echo "=== selftest 9: 送り先が O1 の受け口か（2026-12-09）==="
  build; expect_green "送り先（g1-submit.json）が O1 の受け口の設定と一致する" "基準と同じ中身"
  build; printf '{"endpoint":"g1"}\n' > "${w_dir}/g1-submit.json"
  expect_red "O1 の受け口の設定と一致しない" "フォルダの送り先を別の設定に替える"
  build; printf '{"endpoint":"g1"}\n' > "${w_dir}/g1-submit.json"
  ( cd "$fix/dist" && rm -f win.zip && python3 -c "
import os, zipfile
with zipfile.ZipFile('win.zip', 'w') as z:
    for d, _, fs in os.walk('S1_実施用_Windows'):
        for f in fs: z.write(os.path.join(d, f))
" ); ARGS=(--audience self --dist "$fix/dist/win.zip" --os-only windows)
  expect_red "O1 の受け口の設定と一致しない" "zip の送り先を別の設定に替える"
  build; printf '{"secret":"SELFTEST-LEAK-%s"}\n' "$$" > "${m_dir}/g1-submit.json"
  out_="$(run_gate_)"
  if printf '%s' "${out_}" | grep -q "SELFTEST-LEAK-"; then
    echo "  ❌ 送り先の不一致の知らせに設定の値が出る"; sf=$((sf+1))
  else
    echo "  ✅ 送り先の不一致の知らせに設定の値が出ない"; sp=$((sp+1))
  fi
  build; ARGS=(--audience self --dist "${w_dir}" --dist "${m_dir}" --o1-ref "$fix/no-such-ref.json")
  expect_red "O1 の受け口の設定が無いので送り先を照らせない" "基準のファイルが無い"
  # 基準を渡さないと本線のチェックアウト（ここでは selftest の作業木）の Form_O1/o1_submit.json を見る
  build; REF_OFF=1; expect_red "O1 の受け口の設定が無いので送り先を照らせない" "--o1-ref を省き既定の場所に無い"
  mkdir -p "$fix/w/Form_O1"; cp "$fix/o1ref.json" "$fix/w/Form_O1/o1_submit.json"
  expect_green "送り先（g1-submit.json）が O1 の受け口の設定と一致する" "--o1-ref を省き既定の場所にある"
  REF_OFF=0
  build; printf 'not json\n' > "${w_dir}/g1-submit.json"
  expect_red "JSON として読めない" "送り先が JSON でない"

  # 基準の門（selftest 0）は手跡の検査も含めて全部緑のまま（上の expect_rc 0 で兼ねる）。

  echo
  echo "────────────────────────────────────────"
  echo "  selftest: 通過 ${sp} 件 / 失敗 ${sf} 件"
  if [ "${sf}" -eq 0 ]; then
    echo "  ✅ 門の各検査は実際に発火している。"
    return 0
  fi
  echo "  ❌ 空回りしている検査がある。上の ❌ を直すこと。"
  return 1
}

if [ "$MODE" = selftest ]; then
  selftest; exit $?
fi

run_checks

echo
echo "────────────────────────────────────────"
echo "  通過 ${PASS} 件 / 未達 ${FAIL} 件（--audience ${AUDIENCE}）"
if [ "${FAIL}" -eq 0 ]; then
  echo "  ✅ 段 1 の配布物を配ってよい状態です（${AUDIENCE}）。"
  exit 0
fi
echo "  ❌ まだ配れません。上の ❌ を全部消すこと。"
echo "────────────────────────────────────────"
exit 1
