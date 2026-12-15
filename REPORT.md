# AI RESOURCE WIDGET 制作報告（2026-12-16）
- 既存ガジェット照合：ワークスペース内にAI残量ガジェット実体なし（WIDGET GENESIS設計書のみ）。最小新規として単一HTML+data.json+collect.pyで制作。
- OSS検査：CodexBar（steipete/CodexBar、MIT、macOS 14+メニューバー専用）はiPhone/Linuxプレビュー用途に不適合のため不採用。外部コードは実行していない。
- 実測：AGY usage（Gemini系 週間残90%/5時間100%、Claude・GPT系 週間残32%/5時間73%）、Muse利用状況（週間枠100%使用・追加トークン残988M）、Codex rate_limits参考値（5時間0%使用/週間24%使用）。
- 未取得：ChatGPT/DOT、Claude単体（正規取得手段未確認。推測で埋めていない）。
- 更新：collect.pyでAGY分を再取得しdata.json差し替え。
- 自動定期更新（2026-12-16 03:37ウォルト指示で設定）：cron `ai-resource-widget-hourly-update`（1時間間隔、Asia/Tokyo）が update.sh を実行し、AGY残量を実測再取得して変化時のみGitHub Pagesへpush。agy usageは残量照会のみでモデル枠を消費しない。Codex/Museは前回実測値のまま、ChatGPT/DOT・Claude単体は未取得表示を維持。設定直後の手動実走でcommit 62ff394 push・配信data.json HTTP 200・03:39表示を実測確認。成功時は無言、失敗時のみ1行報告。
