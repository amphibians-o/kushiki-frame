import json, sys, pathlib
TOOLS = "<LOCAL>/凪のあと、五人で。/09_アニメ/production/tools"
sys.path.insert(0, TOOLS)
from jev_ask import ask  # noqa: E402

here = pathlib.Path(__file__).resolve().parent
p = json.loads((here / "payload.json").read_text(encoding="utf-8"))
out = ask(p["state"], p["questions"])
(here / "result.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("model:", out.get("model"), "| meta:", json.dumps(out.get("_meta"), ensure_ascii=False))
for k, v in (out.get("answers") or {}).items():
    print(k, json.dumps(v, ensure_ascii=False)[:400])
