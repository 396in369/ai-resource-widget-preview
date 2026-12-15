#!/usr/bin/env python3
"""AI RESOURCE WIDGET 残量コレクタ。実測できる範囲のみ data.json を更新する。
- AGY: `agy usage` の出力をパース（Gemini系 / Claude・GPT系、週間・5時間、リセット時刻）
- Codex / Muse: 正規の自動取得手段が未確認のため既存値を保持（手動更新）
- ChatGPT/DOT, Claude単体: 未取得のまま
秘密・セッション・Cookieは読まない・保存しない。
"""
import json, subprocess, os, datetime, pathlib
HERE = pathlib.Path(__file__).parent
JST = datetime.timezone(datetime.timedelta(hours=9))

def agy_usage():
    env = dict(os.environ, PATH=os.path.expanduser("~/.local/bin:") + os.environ["PATH"])
    out = subprocess.run(["agy", "usage"], capture_output=True, text=True, env=env, timeout=60).stdout
    rows = {}
    for line in out.strip().splitlines():
        parts = line.split("\t")
        if len(parts) == 4:
            rows[(parts[0], parts[1])] = (int(parts[2].rstrip("%")),
                datetime.datetime.fromisoformat(parts[3].replace("Z", "+00:00")).astimezone(JST))
    def win(group, label, key):
        pct, reset = rows[(group, key)]
        return {"label": label, "remaining_pct": pct, "reset_jst": reset.strftime("%m/%d %H:%M")}
    return [
        {"name": "AGY Gemini系", "source": "agy usage 実測", "windows": [
            win("Gemini Models", "5時間枠", "Five Hour Limit Remaining"),
            win("Gemini Models", "週間枠", "Weekly Limit Remaining")]},
        {"name": "AGY Claude/GPT系", "source": "agy usage 実測（共有枠）", "windows": [
            win("Claude and GPT models", "5時間枠", "Five Hour Limit Remaining"),
            win("Claude and GPT models", "週間枠", "Weekly Limit Remaining")]},
    ]

def main():
    data = json.loads((HERE / "data.json").read_text())
    fresh = {s["name"]: s for s in agy_usage()}
    data["services"] = [fresh.get(s["name"], s) for s in data["services"]]
    now = datetime.datetime.now(JST)
    data["measured_at_jst"] = now.strftime("%Y-%m-%d %H:%M") + "（AGY再取得、他は前回実測）"
    data["note"] = "1時間ごとに自動更新（AGY分を実測再取得）。Codex/Museは前回実測値、未取得は推測で埋めていない。"
    (HERE / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
    print("updated", data["measured_at_jst"])

if __name__ == "__main__":
    main()
