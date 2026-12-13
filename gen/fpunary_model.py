"""Reference tables and format helpers for the fpunary family (ex200-ex239)."""
import importlib.util
import pickle
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TMP = ROOT / "seeds/fpunary/tmp"

FUNCS = ["exp", "exp2", "exp10", "ln", "log2", "log10", "sin", "tan", "sinh", "tanh", "sigmoid",
         "recip", "sq", "sqrt", "rsq", "rsqrt", "cube", "cbrt", "rcube", "rcbrt"]
FMTS = {"bf16": (8, 7, 127, 0x40), "fp16": (5, 10, 15, 0x200)}  # E, M, bias, NaN mantissa


def bench_info(b):
    i = int(str(b)[2:]) - 200
    fmt = "bf16" if i < 20 else "fp16"
    return fmt, FUNCS[i % 20]


def bench_of(fmt, func):
    return f"ex{200 + (0 if fmt == 'bf16' else 20) + FUNCS.index(func)}"


def ref_table(bench):
    TMP.mkdir(parents=True, exist_ok=True)
    p = TMP / f"{bench}.ref.pkl"
    if p.exists():
        return pickle.loads(p.read_bytes())
    spec = importlib.util.spec_from_file_location(bench, ROOT / f"ref/{bench}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    F = [mod.f(x) for x in range(1 << 16)]
    p.write_bytes(pickle.dumps(F))
    return F
