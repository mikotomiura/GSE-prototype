"""打鍵の面の変換（conditions.md D2）。1 セッションの押下の列 [(t_ms, カテゴリ)]（t0 = 0 からの整数 ms）にかける。

面: 1 速さ・2 直し・3 休止・4 混ぜ（速さ → 直し → 休止の順）。λ = 0 は恒等（ビットで同じ）。
変異: x7 直しの追加の確率を r · exp(c) にし、c = 0 でも足す。
"""
import math

DEL = ("backspace", "delete")
PAUSE_MS = 2000
MUT = set()
SPEED, CORR, PAUSE, MIX = 1, 2, 3, 4


def _rebuild(pr, newgap):
    """間隔 d_i = t_i − t_{i−1}（頭は 0 から）を newgap(d) に替えて積み直す。"""
    out, prev, cur = [], 0, 0
    for t, c in pr:
        d = t - prev
        prev = t
        cur += newgap(d)
        out.append((cur, c))
    return out


def speed(pr, a):
    """d < 2000 の間隔を min(round(d · a), 1999) に。a = 1 は写し。"""
    if a == 1.0:
        return list(pr)
    return _rebuild(pr, lambda d: min(int(round(d * a)), PAUSE_MS - 1) if d < PAUSE_MS else d)


def pause(pr, b):
    """d ≥ 2000 の間隔を max(round(d · b), 2000) に。b = 1 は写し。"""
    if b == 1.0:
        return list(pr)
    return _rebuild(pr, lambda d: max(int(round(d * b)), PAUSE_MS) if d >= PAUSE_MS else d)


def runs(pr):
    """削除の連なり（backspace か delete が続く最大の区間）の (頭, 尾) の番号。"""
    out, i, n = [], 0, len(pr)
    while i < n:
        if pr[i][1] in DEL:
            j = i
            while j + 1 < n and pr[j + 1][1] in DEL:
                j += 1
            out.append((i, j))
            i = j + 1
        else:
            i += 1
    return out


def add_gap(pr):
    """足す押下の間隔: そのセッションの 2 秒未満の間隔の中央値（四捨五入・1〜1999）。無ければ 1999（R1-3）。"""
    gs = sorted(d for d in (b[0] - a[0] for a, b in zip([(0, None)] + list(pr[:-1]), pr)) if d < PAUSE_MS)
    if not gs:
        return PAUSE_MS - 1
    n = len(gs)
    m = gs[n // 2] if n % 2 else 0.5 * (gs[n // 2 - 1] + gs[n // 2])
    return max(1, min(int(math.floor(m + 0.5)), PAUSE_MS - 1))


def correct(pr, c, rng):
    """削除の連なりの頻度を exp(c) 倍にする（D2）。乱数は列の頭から順に引く。"""
    if c == 0 and "x7" not in MUT:
        return list(pr)
    rs = runs(pr)
    if c < 0:
        prm = 1.0 - math.exp(c)
        drop, shift_at = set(), {}
        for i, j in rs:
            if rng.random() < prm:
                drop.update(range(i, j + 1))
                if j + 1 < len(pr):
                    # つないだ間隔は、連なりの前の間隔と後の間隔の大きい方を残す（休止を消さない・R1-3）
                    t_prev = pr[i - 1][0] if i > 0 else 0
                    keep = max(pr[i][0] - t_prev, pr[j + 1][0] - pr[j][0])
                    shift_at[j + 1] = shift_at.get(j + 1, 0) + (pr[j + 1][0] - t_prev - keep)
        out, sh = [], 0
        for k, (t, cat) in enumerate(pr):
            sh += shift_at.get(k, 0)
            if k in drop:
                continue
            out.append((t - sh, cat))
        return out
    cand = [k for k in range(len(pr) - 1) if pr[k][1] not in DEL and pr[k][1] != "navigation"]
    r = (len(rs) + 0.5) / (len(cand) + 1)
    q = min(1.0, r * math.exp(c)) if "x7" in MUT else min(1.0, r * (math.exp(c) - 1.0))
    cs = set(cand)
    g = add_gap(pr)
    out, sh = [], 0
    for k, (t, cat) in enumerate(pr):
        out.append((t + sh, cat))
        if k not in cs:
            continue
        if rng.random() < q:
            n = int(rng.geometric(0.5))
            base = t + sh
            for m in range(n):
                out.append((base + g * (m + 1), "backspace"))
            for m in range(n):
                out.append((base + g * (n + m + 1), "alphabetic"))
            sh += 2 * n * g
    return out


def check(pr):
    if any(type(t) is not int or t < 0 for t, _ in pr):
        raise ValueError("変換の後の時刻が 0 以上の整数でない")
    if any(b[0] < a[0] for a, b in zip(pr, pr[1:])):
        raise ValueError("変換の後の列が時刻の順でない")
    return pr


def apply(pr, lam, d, face, rng):
    """d: 向き (δ_速さ, δ_直し, δ_休止)。face: 1〜4。rng は直しだけが使う。"""
    if lam == 0 and "x7" not in MUT:
        return list(pr)
    if face in (SPEED, MIX):
        pr = speed(pr, math.exp(lam * d[0]))
    if face in (CORR, MIX):
        pr = correct(pr, lam * d[1], rng)
    if face in (PAUSE, MIX):
        pr = pause(pr, math.exp(lam * d[2]))
    return check(pr)
