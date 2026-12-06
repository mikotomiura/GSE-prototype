# 設計

- 変更対象: `.claude/skills/macos-app-verification/SKILL.md`（新規）・`CLAUDE.md`（表に 1 行）
- 評価: empirical-prompt-tuning の Lite。シナリオは「右の縁のタブを押してもフォーカスを奪わないかを開発版で確かめる手順書を、実行せずに作る」。実行役は Read・Grep・Glob だけを使い、何も起動しない（本人の gse-next が記録中のため）。
- 要件チェックリストは 7 項目・[critical] 2 つ（別の identifier と実行ファイル名での起動／前面の pid での判定）。iter ごとの結果は tasklist.md に書く。
