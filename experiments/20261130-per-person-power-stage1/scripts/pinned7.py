"""読み込む先（conditions.md D5）を写さずに読み込む。SHA-256 が 1 つでも違えば止める。

- EY: 重みを見る目 v2 の eye.py（E1）
- DT・H・ml: tau-extend（sens の pinned.py が 4 本を照らす）
- AN・RS・SY: sens の analysis.py・run_synth.py・synth.py
- TEN: D の ten.py（rule・detected）
- SZ・CA: 記号化キットの symbolizer.py と adapters/coauthor.py
"""
import hashlib
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.realpath(os.path.join(HERE, ".."))
REPO = os.path.realpath(os.path.join(EXP, "..", ".."))
EXPS = os.path.join(REPO, "experiments")
KIT = os.path.join(REPO, "papers", "per-person-learning", "kit", "symbols")
SENS = os.path.join(EXPS, "20261110-per-person-sensitivity", "scripts")
TAU = os.path.join(EXPS, "20261104-timeseries-tau-extend", "scripts")
TEN_DIR = os.path.join(EXPS, "20261112-sensitivity-ten-seeds", "scripts")
EYE_PY = os.path.join(EXPS, "20261126-per-person-weight-eye-v2", "scripts", "eye.py")
CSV = os.path.join(KIT, "hashes", "coauthor_sha256.csv")

PINNED = {
    EYE_PY: "0a966e86dcebebe811cc3442f3b96d5bf72707818f3cba1c17c1676010f1e435",
    os.path.join(SENS, "pinned.py"): "02317ec7174be93aa60c18a022ba411d5652cc1f97aab7fd1c0408e254ab8006",
    os.path.join(TAU, "hmm2.py"): "d71f4c206789b2dd33e2acc1569ac69a75006be2d33de227f7f094456a3966bc",
    os.path.join(TAU, "data.py"): "dd93d58b5f942e72a89c77023237eb22f9e6cfa5849aa4e318b74990f6d182e5",
    os.path.join(TAU, "ml.py"): "93a3935cef367f1702d2aa4d51715b428945be3dd29a1962aa7aaecaaf64701c",
    os.path.join(TAU, "hmm_b.py"): "f86cca1fd864a29998c94c8ca451f6b5d060113ce4538f10f6d3d6d02fffff8a",
    os.path.join(SENS, "analysis.py"): "ce20b5855bbe89cbe635f6af40e6f5993f9cb0ff3e47d8771ccd7bbfdfb3f4ef",
    os.path.join(SENS, "run_synth.py"): "103ad29bcae6eee2b7c95fa117906a7098399effe494203b00775b7f2d951f5f",
    os.path.join(SENS, "synth.py"): "41c60dd5ec954f6d1bd526560c318f96847641533e31f3826f099fb443d64ee3",
    os.path.join(TEN_DIR, "ten.py"): "0071816b5d12b73e5a6a96641c579a80830116e0a9165bc890a8fe900fea289a",
    os.path.join(TEN_DIR, "pinned5.py"): "7f8674c4fe13befe825bfbacff1309bd58234f13654f3bc8168e2783ab3b8574",
    os.path.join(EXPS, "20261110-per-person-sensitivity", "results", "calibration.json"):
        "d8c8c55f05e03f70e6c44b49789af4b46c95f3d6f99bcd570851a8bb2fe3f18d",
    os.path.join(KIT, "symbolizer.py"): "41e469077d56cc27400fbdf987b465b9bc98f90ea95163e08b97458e04df5b4b",
    os.path.join(KIT, "constants.json"): "02026505567ec2f8d310c84f8fa57a1899ceca6b1d1c77fe41ac45cc1e955eed",
    os.path.join(KIT, "adapters", "coauthor.py"): "f79c03f9fa138d7bb08ca961d7223c5aee5ab290e21918b3e2568439434c6638",
    os.path.join(KIT, "adapters", "categories.py"): "d41ec7a663b194e90969c1f548f00276043da72efcd55e6f9cbcaaeaf9fa30eb",
    os.path.join(KIT, "adapters", "__init__.py"): "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    CSV: "a4285ba10c5ecd06434bfe904c705cf45186059b8213cc40b889dfbc643c28da",
}


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def hashes():
    """読み込む先の SHA-256（鍵は repo からの相対パス・区切りは /）。"""
    return {os.path.relpath(p, REPO).replace(os.sep, "/"): sha(p) for p in PINNED}


_bad = sorted(os.path.relpath(p, REPO).replace(os.sep, "/") for p, v in PINNED.items() if sha(p) != v)
if _bad:
    sys.exit("読み込む先の SHA-256 が条件の値と違う（conditions.md D5）: %r" % _bad)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


# 重みを見る目 v2 の eye.py は名前で読み込まない（同じディレクトリの selftest.py などに影されない）
EY = _load("eye_v2", EYE_PY)
# tau-extend（sens の pinned.py が照らして sys.path の頭に入れる）・sens・D の ten.py
if SENS not in sys.path:
    sys.path.append(SENS)
import pinned as _sens_pinned  # noqa: E402
from pinned import DT, H, ml  # noqa: E402,F401
import analysis as AN  # noqa: E402,F401
import run_synth as RS  # noqa: E402,F401
import synth as SY  # noqa: E402,F401
if TEN_DIR not in sys.path:
    sys.path.append(TEN_DIR)
TEN = _load("ten_d", os.path.join(TEN_DIR, "ten.py"))
# 記号化キット（標準ライブラリだけ）
if KIT not in sys.path:
    sys.path.append(KIT)
SZ = _load("kit_symbolizer", os.path.join(KIT, "symbolizer.py"))
from adapters import coauthor as CA  # noqa: E402,F401
# 自分の scripts を必ず頭に（tau-extend の selftest.py などに影されない）
if HERE in sys.path:
    sys.path.remove(HERE)
sys.path.insert(0, HERE)
CONST = SZ.load_constants()


def clean_muts():
    """読み込んだ先の MUT が空であることを確かめる（本計算の前）。"""
    for m in (EY, DT, H, ml, SY, TEN):
        if getattr(m, "MUT", set()):
            raise RuntimeError("読み込んだ先に変異が入っている: %s" % m.__name__)
