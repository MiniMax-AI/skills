# Installing MiniMax Skills for Google Antigravity

Install MiniMax skills in Google Antigravity (`agy`) either as a native plugin (recommended) or via `skills.json` if you want a git-tracked checkout with selective skill filtering.

## Prerequisites

- Google Antigravity CLI (`agy`) installed
- Git (required for manual clone or `skills.json` installation)

## Option 1 (Recommended): Native Plugin via `agy` CLI

Install directly from GitHub:

```bash
agy plugin install https://github.com/MiniMax-AI/skills
```

### Verify

```bash
agy plugin list --json
```

Confirm that `minimax-skills` appears with `"source": "antigravity"` and the expected skills listed.

### Invoking Skills

In Antigravity CLI, invoke plugin skills with the plugin namespace prefix:

```text
/minimax-skills:minimax-pdf
```

Antigravity can also activate skills automatically based on your prompt.

### Manual Placement Alternative

If you prefer managing the plugin via Git instead of `agy plugin install`, clone directly into an Antigravity plugin discovery directory:

- **Global (personal):**
  ```bash
  git clone https://github.com/MiniMax-AI/skills.git ~/.gemini/config/plugins/minimax-skills
  ```
- **Project (workspace-scoped):**
  ```bash
  git clone https://github.com/MiniMax-AI/skills.git .agents/plugins/minimax-skills
  ```

Note: `agy plugin list` only lists global plugins under `~/.gemini/config/plugins/` (manual global clones appear without a `source` field); workspace plugins under `.agents/plugins/` are discovered automatically at session runtime.

### Updating

`agy plugin` does not provide a separate `update` subcommand. Re-run `install` to replace the existing plugin copy (your enable/disable state is preserved in `config.json`):

```bash
agy plugin install https://github.com/MiniMax-AI/skills
```

If you cloned manually, pull updates with `git pull` inside the cloned directory.

### Manage or Uninstall

```bash
agy plugin disable minimax-skills
agy plugin enable minimax-skills
agy plugin uninstall minimax-skills
```

## Option 2: Selective / Git-Tracked Install via `skills.json`

Use this method if you want to track updates with Git and exclude specific skills (for example, `buddy-sings`).

1. **Clone outside auto-scanned `plugins/` and `skills/` directories:**

   ```bash
   git clone https://github.com/MiniMax-AI/skills.git ~/.gemini/config/minimax-skills
   ```

2. **Add an entry to `~/.gemini/config/skills.json`** (preserve any existing `entries`, `inherits`, or filters; keep `exclude` **inside** the `entries[]` object rather than at the top level):

   ```json
   {
     "entries": [
       {
         "path": "minimax-skills/skills",
         "exclude": ["buddy-sings"]
       }
     ]
   }
   ```

   - Relative paths in `~/.gemini/config/skills.json` resolve from `~/.gemini/config/`.
   - If you clone elsewhere, use an absolute path — `~` is **not** expanded in `skills.json` (for example on Windows, use an escaped absolute path such as `"C:\\Users\\YOUR_USERNAME\\minimax-skills\\skills"`).

3. **Invoking and updating:**

   Skills loaded via `skills.json` are un-namespaced and invoked directly as `/<skill-name>` (for example, `/minimax-pdf`).

   To update:

   ```bash
   cd ~/.gemini/config/minimax-skills && git pull
   ```

   Then run `/skills reload` or start a new Antigravity CLI conversation to pick up changes.

## Notes and Known Limitations

- **Choose one installation method** (native plugin **or** `skills.json`) to avoid duplicate skill entries.
- **Un-namespaced `skills.json` entries:** skills registered through `skills.json` are un-namespaced and follow standard Antigravity precedence (workspace > personal > built-in).
- **Large `SKILL.md` body warnings:** `android-native-dev` (28,081 bytes / 884 lines) and `fullstack-dev` (33,705 bytes / 1,038 lines) exceed Antigravity's 24,000-byte preload cap (producing validator warnings) and 800-line per-read ceiling; the remaining tail lines remain readable via follow-up file reads.
- **`buddy-sings`:** depends on Claude Code `/buddy` data and `~/.claude/` paths; Antigravity-only operation is unverified. Use `entries[].exclude` in Option 2 if you do not need it.
- **Local scope:** local plugin and `skills.json` installations apply to your local machine and do not carry over to Remote Agents.
