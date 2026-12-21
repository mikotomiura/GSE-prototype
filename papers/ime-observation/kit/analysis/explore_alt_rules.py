#!/usr/bin/env python3
# kit: selftest
"""Exploratory analysis, not registered: the reference sessions against the rows of other session rules (macOS cells).

  explore_alt_rules.py --run RUN --config CONFIG --seed N --seed-file SEED --registered E1_DETECTION --out OUT.json
  explore_alt_rules.py --selftest

Why. On macOS the logger infers each conversion session from key presses, and the registered comparison of the
reference with the logger's specified rows (gt_pred, spec_predict.py) places most of the disagreement where the
sessions that the rules define differ from those of the reference. This script asks whether the agreement changes when
the rules change. It applies other rules to the same presses and compares their rows with the same reference sessions,
with the same matching and measures. The logger is not changed and its observation is not read: every rule is
evaluated as a prediction from what was sent (the oracle and the plan), as gt_pred is.

Rules. Each changes one transition of the specified session machine (spec_predict._Machine), and each answers one of
the disagreements that the registration (section 6.4) expected from the rules before any data:

  R0       the specified rules (the registered gt_pred; reproduced before anything is written)
  R_punct  the minus, comma and period keys (spec_predict.READING_CLOSERS) are keys of the reading: they take the
           transition of a letter (the candidate window goes off; a session opens if none is open) instead of closing
  R_bs     while no Space (or, with R_tab, no Tab) has been pressed since the session opened, the session counts the
           characters of its reading; each Backspace removes one, and the Backspace that removes the last closes the
           session as abandoned. The characters are those the input method shows for the letter keys typed, read with
           the romanisation table of the plan generator (kit/gen/romaji.py): a kana counts its characters, a doubled
           consonant before a kana counts as one (the small tsu), and a key not yet part of a kana counts as one. Letter
           keys typed after a Backspace add to what remains. After a Space, Backspace keeps the specified transition.
           The rule reads which letter key was pressed (in memory; the macOS logger's event tap receives it, and the
           specified rules do not use it); nothing more would be recorded.
  R_tab    a Tab pressed while a session is open takes the transition of Space (the candidate window goes on) instead
           of closing the session; a Tab outside a session is as specified
  R_all    the three together

Not evaluated: with live conversion on, the reference closes a session at the second of two Returns or Escapes; a rule
that follows it needs the live-conversion setting, which the logger does not observe.

Comparison. The reference sessions are gt_sessions.assemble (definition macos_def). The rows of each rule are matched
with match.evaluate as pipeline.run_stages matches gt_pred, with the registered settings. The long trials that the
primary scope (under_limit) sets aside are those of the specified rules (R0) for every rule, so that every rule is
compared on the same trials and the same reference sessions; all_trials is given as well. Reported per rule and scope:
the detection metrics per stratum (scenario, speed) and pooled, those of the prediction layers of R0, and the pooled
recall and precision of the targets (S6 and S10 over the speeds; the layer closing_key_in_reading); per rule other than
R0, the difference of pooled recall and of pooled precision from R0, with a 95% percentile interval from a bootstrap
that resamples blocks (descriptive; the pairs of a block move together for both rules).

Check. The detection view of R0 for macos_def, gt_pred, under_limit and all_trials must equal that of the registered
result file (--registered, e1_detection.json) in every key that pipeline writes: every count, string and flag exactly,
and every float to a relative 1e-12 (the registered file was computed with Python 3.14 on macOS, and the last digits of
a Wilson bound differ between Python versions; the largest difference is recorded). On any other difference nothing is
written and the exit status is 2. The merge recount of deviation D10 must not be switched on (IME_MATCH_MERGE_RECOUNT unset),
because the registered file was computed without it.

Exit: 0 = written / 1 = selftest failure / 2 = usage error, unreadable or invalid input, or the check failed
"""
import argparse
import hashlib
import json
import os
import random
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_KIT = os.path.dirname(_HERE)
for _p in (_HERE, os.path.join(_KIT, "gen")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import gt_sessions  # noqa: E402
import match  # noqa: E402
import pipeline  # noqa: E402
import romaji  # noqa: E402
import spec_predict  # noqa: E402
import stats  # noqa: E402

FORMAT = "alt-rules/1"
RULES = ("R0", "R_punct", "R_bs", "R_tab", "R_all")
FLAGS = {"R0": (False, False, False), "R_punct": (True, False, False), "R_bs": (False, True, False),
         "R_tab": (False, False, True), "R_all": (True, True, True)}
DESCRIPTIONS = {
    "R0": "the specified rules (spec_predict.py)",
    "R_punct": "minus, comma and period are keys of the reading (the transition of a letter)",
    "R_bs": "before a Space, the Backspace that deletes the last character of the reading closes the session as "
            "abandoned (characters counted with the romanisation table of kit/gen/romaji.py)",
    "R_tab": "Tab inside a session takes the transition of Space",
    "R_all": "R_punct, R_bs and R_tab together",
}
SCOPES = ("under_limit", "all_trials")
DEFINITION = "macos_def"
COMPARISON = "gt_pred"
TARGETS = {"R_punct": ("layer", "closing_key_in_reading"), "R_bs": ("scenario", "S6"), "R_tab": ("scenario", "S10")}
VK_TAB = 0x09
# The virtual-key codes of the minus, comma and period keys (macOS key codes 0x1B, 0x2B, 0x2F through keymap.rs).
PUNCT_VK = {0xBD: "-", 0xBC: ",", 0xBE: "."}
CODE_FILES = ("analysis/explore_alt_rules.py", "analysis/spec_predict.py", "analysis/match.py", "analysis/gt_sessions.py",
              "analysis/pipeline.py", "analysis/stats.py", "gen/romaji.py")
NOTE = ("Exploratory analysis, not registered (decision recorded before it was run): the reference sessions against the "
        "rows of other session rules, predicted from what was sent. The logger, its observation and every registered "
        "value are unchanged.")


class InputError(ValueError):
    """An input the analysis cannot use, or a failed check (exit 2)."""


# ---------------------------------------------------------------- the characters of a reading

def shown_length(chars):
    """The number of characters the input method shows for a string of romanisation characters (letters, '-', ',',
    '.', digits): the longest match of the generator's table gives a kana (counted by its characters), a doubled
    consonant before a kana gives the small tsu, and any other character is shown as it is (one)."""
    n, i = 0, 0
    while i < len(chars):
        if (i + 1 < len(chars) and chars[i] == chars[i + 1] and chars[i] in romaji._DOUBLABLE
                and romaji._match(chars, i + 1) is not None):
            n += 1
            i += 1
            continue
        tok = romaji._match(chars, i)
        if tok is None:
            n += 1
            i += 1
        else:
            n += len(romaji._REV[tok])
            i += len(tok)
    return n


def _char_of(vk):
    if 0x41 <= vk <= 0x5A:
        return chr(vk + 0x20)
    if 0x30 <= vk <= 0x39:
        return chr(vk)
    return PUNCT_VK.get(vk)


# ---------------------------------------------------------------- the session machine with variants

class AltMachine(spec_predict._Machine):
    """spec_predict._Machine with the variants of R_punct, R_bs and R_tab (all off: the specified machine)."""

    def __init__(self, limit_ms=spec_predict.LIMIT_MS, punct=False, bs=False, tab=False):
        spec_predict._Machine.__init__(self, limit_ms)
        self.punct, self.bs, self.tab = punct, bs, tab
        self._reset()

    def _reset(self):
        self.buf, self.offset, self.converted = "", 0, False

    def _close(self, t, trial, end, abandon=False):
        spec_predict._Machine._close(self, t, trial, end, abandon)
        self._reset()

    def _apply(self, vk, t, trial):
        if self.start is not None and trial is not None:
            self.trials.add(trial)
        if not self.is_open:
            self._close(t, trial, "row")
            return
        c = spec_predict.vk_class(vk)
        if self.punct and vk in PUNCT_VK:
            c = spec_predict.ALNUM
        if self.tab and vk == VK_TAB and self.start is not None:
            c = spec_predict.SPACE
        if c == spec_predict.ALNUM:
            self.active = False
            if self.start is None:
                self.start, self.start_trial, self.nav = t, trial, 0
                self._reset()
                if trial is not None:
                    self.trials.add(trial)
            ch = _char_of(vk)
            self.buf += ch if ch is not None else "?"
        elif c == spec_predict.SPACE:
            if self.start is not None:
                self.converted = True
                if not self.active:
                    self.active = True
        elif c == spec_predict.ENTER:
            self._close(t, trial, "row")
        elif c == spec_predict.ESC:
            self._close(t, trial, "row", abandon=True)
        elif c == spec_predict.BACK:
            self.active = False
            if self.bs and self.start is not None and not self.converted:
                left = self.offset + shown_length(self.buf) - 1
                if left <= 0:
                    self._close(t, trial, "row", abandon=True)
                else:
                    self.offset, self.buf = left, ""
        elif c == spec_predict.ARROW:
            if self.start is not None:
                self.nav += 1
        elif c == spec_predict.MODE:
            pass
        else:
            self._close(t, trial, "row")


def predict_rows(oracle, plan, keymap, machine):
    """spec_predict.predict_rows with the machine given."""
    m = machine
    for n, row in enumerate(oracle["rows"]):
        kind, t = row["kind"], row["t_wall_ms"]
        where = "oracle row %d" % (n + 1)
        if kind == "block_begin":
            m.key(spec_predict.MAC_TO_VK[spec_predict.MAC_KANA], True, t, None)
            m.key(spec_predict.MAC_TO_VK[spec_predict.MAC_KANA], False, t, None)
        elif kind == "marker":
            names = plan["markers"].get(row.get("block_id"))
            seq = row.get("seq")
            if names is None or not isinstance(seq, int) or isinstance(seq, bool) or not 0 <= seq < len(names):
                raise InputError("%s: marker seq %r has no key in the plan" % (where, seq))
            vk = spec_predict.mac_to_vk(spec_predict._code(names[seq], keymap, where))
            m.key(vk, True, t, None)
            m.key(vk, False, t, None)
        elif kind == "sent":
            name = row.get("key")
            if not isinstance(name, str) or not isinstance(row.get("down"), bool):
                raise InputError("%s: a sent row needs key and down" % where)
            if name in spec_predict.PSEUDO_KEYS:
                continue
            m.key(spec_predict.mac_to_vk(spec_predict._code(name, keymap, where)), row["down"], t, row.get("trial_id"))
    m.finish()
    return m.sessions


def predict(oracle_bytes, plan_bytes, keymap, rule, limit_ms=spec_predict.LIMIT_MS):
    """spec_predict.predict with the machine of the rule (only what as_obs_bytes reads, plus the counts)."""
    plan = spec_predict.parse_plan(plan_bytes)
    oracle = gt_sessions.parse_oracle(oracle_bytes)
    if not isinstance(oracle["plan_sha256"], str) or oracle["plan_sha256"].lower() != plan["sha256"]:
        raise InputError("plan: SHA-256 does not match the oracle header's plan_sha256")
    punct, bs, tab = FLAGS[rule]
    sessions = predict_rows(oracle, plan, keymap, AltMachine(limit_ms, punct, bs, tab))
    counts = {"row": 0, "truncated": 0, "open": 0}
    for s in sessions:
        counts[s["end"]] += 1
    return {"inputs_sha256": {"oracle": hashlib.sha256(oracle_bytes).hexdigest(), "plan": plan["sha256"]},
            "counts": counts, "sessions": sessions}


# ---------------------------------------------------------------- comparison

def _pooled_of(rows, keep):
    """Recall and precision over the strata rows for which keep(stratum) holds (counts summed, Wilson intervals)."""
    x = n_gt = n_obs = 0
    for r in rows:
        st = r["stratum"]
        if isinstance(st, dict) and keep(st):
            x += r["n_pairs"]
            n_gt += r["n_gt"]
            n_obs += r["n_obs"]
    return {"recall": match._prop(x, n_gt), "precision": match._prop(x, n_obs), "n_gt": n_gt, "n_obs": n_obs,
            "n_pairs": x}


def _slim(row):
    return dict((k, row[k]) for k in ("stratum", "n_gt", "n_obs", "n_pairs", "recall", "precision"))


def _block_counts(m_out, plan_rows, oracle):
    """{block: (n_gt, n_pairs, n_obs)} of a match output; a session or row outside every trial has the block None."""
    block_of = dict((r.get("trial_id"), r.get("block_id")) for r in plan_rows if r.get("kind") == "trial")
    trials = sorted(oracle["trials"], key=lambda t: (t["begin_wall_ms"], t["end_wall_ms"]))
    begins = [t["begin_wall_ms"] for t in trials]
    off = m_out["config"]["obs_end_offset_ms"]

    def obs_block(r):
        lo, hi = match.obs_interval(r, off)
        return block_of.get(match._assign_trial(lo, hi, trials, begins))
    rows = match.detection_metrics(m_out["matching"], {"gt": lambda s: block_of.get(s.get("trial_id")),
                                                       "obs": obs_block}, m_out["config"]["theta"], off)
    return dict((r["stratum"], (r["n_gt"], r["n_pairs"], r["n_obs"])) for r in rows)


def _sub_seed(seed, *tags):
    h = hashlib.sha256((":".join([str(seed)] + [str(t) for t in tags])).encode("utf-8")).digest()
    return int.from_bytes(h[:8], "big")


def difference(base, other, B, seed):
    """Pooled recall and precision of other minus those of base ({block: (n_gt, n_pairs, n_obs)}), each with a 95%
    percentile interval from a bootstrap of B resamples of the blocks."""
    blocks = sorted(set(base) | set(other), key=lambda b: (b is None, str(b)))
    cl = [((base.get(b, (0, 0, 0)) + other.get(b, (0, 0, 0))),) for b in blocks]

    def ratio(a, b):
        return a / b if b else 0.0

    def stat(measure):
        i = 0 if measure == "recall" else 2

        def f(sample):
            s = [sum(c[0][k] for c in sample) for k in range(6)]
            return ratio(s[4], s[3 + i]) - ratio(s[1], s[i])
        return f
    out = {}
    for measure in ("recall", "precision"):
        full = stat(measure)(cl)
        lo, hi = stats.cluster_bootstrap(cl, stat(measure), B, seed)
        out[measure] = {"diff": full, "ci_block": [lo, hi]}
    out["n_blocks"] = len(cl)
    return out


def _plain(x):
    return json.loads(json.dumps(x))


FLOAT_REL_TOL = 1e-12


def same(a, b, worst):
    """a equals b, every integer, string, boolean and null exactly and every float to FLOAT_REL_TOL relative to b
    (the registered file was computed with Python 3.14 on macOS; the last digits of a Wilson bound can differ between
    Python versions). worst[0] keeps the largest absolute difference of a float."""
    if type(a) is not type(b):
        return False
    if isinstance(a, bool) or a is None or isinstance(a, str):
        return a == b
    if isinstance(a, float):
        d = abs(a - b)
        worst[0] = max(worst[0], d)
        return d <= FLOAT_REL_TOL * max(1.0, abs(b))
    if isinstance(a, int):
        return a == b
    if isinstance(a, dict):
        return sorted(a) == sorted(b) and all(same(a[k], b[k], worst) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(same(x, y, worst) for x, y in zip(a, b))
    return False


def analyse(run_dir, config_path, seed, seed_file, registered_path):
    if os.environ.get("IME_MATCH_MERGE_RECOUNT"):
        raise InputError("IME_MATCH_MERGE_RECOUNT is set; the registered file was computed without the recount")
    if pipeline.read_seed_file(seed_file) != seed:
        raise InputError("--seed differs from the seed file")
    cfg_bytes = pipeline._read_regular(config_path, "config")
    cfg = pipeline.parse_config(cfg_bytes, os.path.dirname(os.path.abspath(config_path)))
    rules_bytes = pipeline._read_regular(cfg["gt_rules"], "rules")
    run = pipeline.load_run(run_dir)
    if run["aborted"]:
        raise InputError("the run was aborted")
    f = run["files"]
    label = run["label"]
    plan_rows = [json.loads(ln) for ln in f["plan"].decode("utf-8").split("\n") if ln.strip()]
    if plan_rows[0].get("os") != "macos":
        raise InputError("the rules model the macOS logger only")
    with open(registered_path, "rb") as fh:
        registered = json.loads(fh.read().decode("utf-8"))
    reg_cell = (registered.get("cells") or {}).get(label)
    if reg_cell is None:
        raise InputError("the registered file has no cell %s" % label)
    if registered.get("config_sha256") != pipeline._sha(cfg_bytes) or registered.get("rules_sha256") != pipeline._sha(rules_bytes):
        raise InputError("the configuration or the rule file differs from those of the registered file")
    keymap = spec_predict.load_keymap(spec_predict.DEFAULT_KEYMAP)
    sc = pipeline._stage_configs(cfg, seed, label)
    sessions = gt_sessions.assemble(f["gt"], f["oracle"], rules_bytes, f["plan"])
    sess_bytes = gt_sessions.render(sessions)
    oracle = gt_sessions.parse_oracle(f["oracle"])
    scope_pred = spec_predict.predict(f["oracle"], f["plan"], keymap, cfg["limit_ms"])
    scope_bytes = spec_predict.render(scope_pred)
    results, blocks, diffs, worst = {}, {}, [], [0.0]
    for rule in RULES:
        pred = predict(f["oracle"], f["plan"], keymap, rule, cfg["limit_ms"])
        obs_bytes = spec_predict.as_obs_bytes(pred)
        results[rule] = {"counts": pred["counts"], "rows_sha256": pipeline._sha(obs_bytes), "scopes": {}}
        for scope in SCOPES:
            m_out = match.evaluate(sess_bytes, DEFINITION, obs_bytes, f["plan"], f["oracle"], sc["match"], scope_bytes,
                                   scope)
            if rule == "R0":
                mine = _plain(dict((k, m_out[k]) for k in pipeline.DETECTION_KEYS))
                want = reg_cell[DEFINITION][COMPARISON][scope]
                for k in pipeline.DETECTION_KEYS:
                    if not same(mine[k], want.get(k), worst):
                        diffs.append("%s, %s: %s differs from the registered file" % (scope, rule, k))
            by = m_out["metrics"]["by_stratum"]
            layers = m_out["diagnostics"]["prediction_layers"]
            targets = {}
            for r, (kind, name) in TARGETS.items():
                if kind == "scenario":
                    targets[r] = dict(_pooled_of(by, lambda st, name=name: st.get("scenario") == name), target=name)
                else:
                    p = layers[name]["pooled"]
                    targets[r] = {"target": name, "recall": p["recall"], "precision": p["precision"],
                                  "n_gt": p["n_gt"], "n_obs": p["n_obs"], "n_pairs": p["n_pairs"]}
            results[rule]["scopes"][scope] = {
                "used": m_out["used"], "set_aside": m_out["scope"]["set_aside"],
                "pooled": _slim(m_out["metrics"]["pooled"]),
                "by_stratum": [_slim(r) for r in by if isinstance(r["stratum"], dict) and r["stratum"].get("scenario")],
                "layers": dict((L, _slim(layers[L]["pooled"]) if layers[L]["pooled"] else None)
                               for L in match.PREDICTION_LAYERS),
                "targets": targets}
            blocks[(rule, scope)] = _block_counts(m_out, plan_rows, oracle)
    if diffs:
        raise InputError("the specified rules do not reproduce the registered file: " + "; ".join(diffs))
    B = cfg["bootstrap_B"]
    for rule in RULES[1:]:
        results[rule]["difference_from_R0"] = dict(
            (scope, difference(blocks[("R0", scope)], blocks[(rule, scope)], B, _sub_seed(seed, "alt_rules", label, scope)))
            for scope in SCOPES)
    return {"format": FORMAT, "note": NOTE, "cell": label, "definition": DEFINITION, "comparison": COMPARISON,
            "scope_long_trials_from": "R0", "rules": dict((r, DESCRIPTIONS[r]) for r in RULES),
            "targets": dict((r, "%s %s" % t) for r, t in TARGETS.items()),
            "seed": seed, "bootstrap": B,
            "registered_check": {"rule": "R0", "keys": list(pipeline.DETECTION_KEYS), "scopes": list(SCOPES),
                                 "result": "identical counts; floats within %g relative" % FLOAT_REL_TOL,
                                 "max_abs_float_difference": worst[0],
                                 "registered_sha256": pipeline._sha(open(registered_path, "rb").read())},
            "inputs_sha256": {"run_json": run["manifest_sha"], "plan": pipeline._sha(f["plan"]),
                              "oracle": pipeline._sha(f["oracle"]), "gt": pipeline._sha(f["gt"]),
                              "config": pipeline._sha(cfg_bytes), "rules": pipeline._sha(rules_bytes)},
            "code_sha256": dict((p, pipeline._sha(open(os.path.join(_KIT, p), "rb").read())) for p in CODE_FILES),
            "results": results}


def render(out):
    return (json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + "\n").encode("utf-8")


# ---------------------------------------------------------------- selftest

_NAMES = {"a": 0x41, "k": 0x4B, "o": 0x4F, "y": 0x59, "t": 0x54, "n": 0x4E, "1": 0x31, "space": 0x20, "enter": 0x0D,
          "esc": 0x1B, "bs": 0x08, "left": 0x25, "tab": 0x09, "minus": 0xBD, "comma": 0xBC, "period": 0xBE,
          "eisu": 0xF0, "kana": 0xF2, "f1": 0x70}


def _run(machine, keys, start=10, step=10):
    machine.key(0xF2, True, 0, None)
    t = start
    for k in keys:
        vk = _NAMES[k]
        machine.key(vk, True, t, "t1")
        machine.key(vk, False, t, "t1")
        t += step
    machine.finish()
    return [(s["start_wall_ms"], s["end_wall_ms"], s["abandon"], s["end"]) for s in machine.sessions]


def _case_shown_length():
    f = []
    for s, n in (("shi", 1), ("kyo", 2), ("nn", 1), ("katta", 3), ("k", 1), ("-", 1), ("ka-", 2), ("ky", 2),
                 ("kk", 2), ("gakkou", 4), ("1", 1), ("", 0)):
        if shown_length(s) != n:
            f.append("shown_length(%r) should be %d, not %d" % (s, n, shown_length(s)))
    return f


def _case_r0_is_specified():
    """R0 equals spec_predict._Machine on random key sequences (with the cut-off) and on the fixture of spec_predict."""
    f = []
    rng = random.Random(7)
    keys = sorted(_NAMES)
    for n in range(400):
        seq = [(rng.choice(keys), rng.choice((5, 50, 400, 9000))) for _ in range(rng.randint(1, 30))]
        out = []
        for m in (spec_predict._Machine(), AltMachine()):
            m.key(0xF2, True, 0, None)
            t = 0
            for k, dt in seq:
                t += dt
                m.key(_NAMES[k], True, t, "t%d" % (t // 3000))
                m.key(_NAMES[k], False, t, "t%d" % (t // 3000))
            m.finish()
            out.append(m.sessions)
        if out[0] != out[1]:
            f.append("R0 differs from the specified machine on random sequence %d" % n)
            break
    plan, oracle = spec_predict._fixture()
    km = spec_predict.load_keymap(spec_predict.DEFAULT_KEYMAP)
    if predict(oracle, plan, km, "R0")["sessions"] != spec_predict.predict(oracle, plan, km)["sessions"]:
        f.append("R0 differs from spec_predict.predict on its fixture")
    return f


def _case_rules():
    f = []
    s = _run(AltMachine(), ["k", "minus", "a", "enter"])
    if s != [(10, 20, False, "row"), (30, 40, False, "row")]:
        f.append("the specified rules should split at minus: %r" % s)
    s = _run(AltMachine(punct=True), ["k", "minus", "a", "comma", "period", "enter"])
    if s != [(10, 60, False, "row")]:
        f.append("R_punct should keep one session across minus, comma and period: %r" % s)
    s = _run(AltMachine(punct=True), ["minus", "a", "enter"])
    if s != [(10, 30, False, "row")]:
        f.append("R_punct: minus should open a session like a letter: %r" % s)
    s = _run(AltMachine(bs=True), ["k", "a", "k", "a", "bs", "bs", "a", "enter"])
    if s != [(10, 60, True, "row"), (70, 80, False, "row")]:
        f.append("R_bs should close as abandoned at the Backspace that deletes the last kana: %r" % s)
    s = _run(AltMachine(bs=True), ["k", "y", "o", "bs", "bs"])
    if s != [(10, 50, True, "row")]:
        f.append("R_bs should count the two characters of kyo: %r" % s)
    s = _run(AltMachine(bs=True), ["k", "a", "k", "a", "bs", "t", "o", "bs", "bs", "enter"])
    if s != [(10, 90, True, "row")]:
        f.append("R_bs should add letters typed after a Backspace to what remains: %r" % s)
    s = _run(AltMachine(bs=True), ["k", "a", "space", "bs", "bs", "enter"])
    if s != [(10, 60, False, "row")]:
        f.append("R_bs should keep the specified Backspace after a Space: %r" % s)
    s = _run(AltMachine(), ["k", "a", "bs", "bs", "enter"])
    if s != [(10, 50, False, "row")]:
        f.append("the specified rules should keep the session open after Backspace: %r" % s)
    s = _run(AltMachine(tab=True), ["k", "a", "tab", "enter"])
    if s != [(10, 40, False, "row")]:
        f.append("R_tab should keep the session open across Tab: %r" % s)
    s = _run(AltMachine(tab=True), ["tab", "k", "enter"])
    if s != [(20, 30, False, "row")]:
        f.append("R_tab: a Tab outside a session should do nothing: %r" % s)
    s = _run(AltMachine(tab=True, bs=True), ["k", "a", "tab", "bs", "enter"])
    if s != [(10, 50, False, "row")]:
        f.append("R_tab with R_bs: a Tab counts as conversion, so Backspace does not close: %r" % s)
    s = _run(AltMachine(punct=True, bs=True), ["k", "a", "minus", "bs", "bs"])
    if s != [(10, 50, True, "row")]:
        f.append("R_all: minus is one character of the reading: %r" % s)
    return f


def _case_difference():
    f = []
    base = {0: (10, 8, 10), 1: (10, 8, 10), 2: (10, 8, 10)}
    same = difference(base, base, 200, 1)
    if same["recall"]["diff"] != 0.0 or same["recall"]["ci_block"] != [0.0, 0.0]:
        f.append("a rule equal to R0 should have a difference of 0 with the interval [0, 0]: %r" % same)
    up = difference(base, {0: (10, 10, 10), 1: (10, 10, 10), 2: (10, 10, 10)}, 500, 1)
    if not (abs(up["recall"]["diff"] - 0.2) < 1e-12 and up["recall"]["ci_block"][0] > 0):
        f.append("a rule with more pairs should have a positive difference with an interval above 0: %r" % up)
    return f


def _case_same():
    f = []
    w = [0.0]
    if not same({"x": 3, "lo": 0.07763122461144725}, {"x": 3, "lo": 0.07763122461144722}, w) or w[0] <= 0:
        f.append("a float differing in its last digits should count as the same and be recorded")
    for a, b in (({"x": 3}, {"x": 4}), ({"x": 3}, {"x": 3.0}), ({"lo": 0.1}, {"lo": 0.1001}), ({"a": 1}, {"b": 1}),
                 ([1, 2], [1]), ({"v": None}, {"v": 0.0}), ({"s": "a"}, {"s": "b"}), ({"t": True}, {"t": 1})):
        if same(a, b, [0.0]):
            f.append("%r and %r should differ" % (a, b))
    return f


def selftest():
    f = []
    for case in (_case_shown_length, _case_r0_is_specified, _case_rules, _case_difference, _case_same):
        f.extend(case())
    for x in f:
        sys.stderr.write("FAIL: %s\n" % x)
    sys.stderr.write("selftest: %s (%d failures)\n" % ("ok" if not f else "FAILED", len(f)))
    return 1 if f else 0


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run")
    ap.add_argument("--config")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--seed-file")
    ap.add_argument("--registered")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not all((a.run, a.config, a.seed is not None, a.seed_file, a.registered, a.out)):
        ap.print_usage(sys.stderr)
        return 2
    if os.path.exists(a.out):
        sys.stderr.write("error: %s exists; it is never overwritten\n" % a.out)
        return 2
    try:
        out = analyse(a.run, a.config, a.seed, a.seed_file, a.registered)
    except (InputError, pipeline.InputError, gt_sessions.InputError, match.InputError, spec_predict.InputError,
            OSError, ValueError) as e:
        sys.stderr.write("error: %s\n" % e)
        return 2
    with open(a.out, "xb") as fh:
        fh.write(render(out))
    sys.stderr.write("written: %s\n" % a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
