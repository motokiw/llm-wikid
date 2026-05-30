# Codex に共有スキルを見せる手順（junction 設定）

Codex CLI は `~/.codex/skills/` の中を自動でスキャンします。
そこに、この `_shared-ai/skills/` への **junction（ショートカットの一種）** を1本作れば、
Codex は共有スキルを普通のフォルダとして読みに行きます。Claude Code 側はすでに CLAUDE.md / AGENTS.md の指示で読めます。

## やること(1回だけ・所要1分)

1. Windows のスタートメニューで「cmd」と打ち、**「管理者として実行」** でコマンドプロンプトを開く。
2. 次の1行をそのまま貼り付けて Enter:

```cmd
mklink /J "%USERPROFILE%\.codex\skills\shared" "C:\Users\Motoki Watabe\Documents\MotokiWiki\_shared-ai\skills"
```

3. `Junction created for ...` と出れば成功。

> もし `~/.codex/skills` フォルダがまだ無くてエラーになる場合は、先に作ってから上を実行:
> ```cmd
> mkdir "%USERPROFILE%\.codex\skills"
> ```

## 確認

新しいコマンドプロンプト（管理者でなくてよい）で:

```cmd
dir "%USERPROFILE%\.codex\skills\shared"
```

`_shared-ai/skills/` の中身（今はまだ空）と同じものが見えれば接続成功です。

## Mac / Linux を使う場合（参考）

```bash
ln -s "<このフォルダのパス>/_shared-ai/skills" "$HOME/.codex/skills/shared"
```

## 補足

- junction はファイルの実体を1つに保ったまま2箇所から見せる仕組みなので、`_shared-ai/skills/` に置いたスキルを編集すれば Codex 側にも即反映されます。
- `_shared-ai/` をクラウドドライブに移動したら、この junction を一度削除（`rmdir "%USERPROFILE%\.codex\skills\shared"`）して、新しいパスで貼り直してください。
- 共有するスキルは **ツール非依存の汎用スキルだけ**にしてください。MotokiWiki のパスや Slack/Gmail 配信に結合した research-lab の社員スキルは、そのままでは Codex で動きません。
