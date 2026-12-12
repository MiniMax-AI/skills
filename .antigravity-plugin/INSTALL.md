# Installing MiniMax Skills for Google Antigravity

Install MiniMax skills in Google Antigravity (`agy`) either as a native plugin (recommended) or via global `skills.json` if you want to exclude specific skills or use un-namespaced `/<skill-name>` commands.

## Prerequisites

- Git
- Google Antigravity CLI (`agy`)

The manual clone and `skills.json` locations are also read by the Antigravity App and IDE; this guide was tested with the CLI on macOS.

## Option 1 (Recommended): Native Plugin via `agy` CLI

The command is the same on macOS, Linux, and Windows:

```bash
agy plugin install https://github.com/MiniMax-AI/skills
```

**Verify:** run `agy plugin list --json` and confirm `minimax-skills` appears with `"source": "antigravity"` (the native manifest was used rather than `"claude-code"` conversion) and the expected skills listed.

**Invoking skills:** In the Antigravity CLI, invoke plugin skills with the plugin namespace prefix (for example, `/minimax-skills:minimax-pdf`), or type `/` and pick the skill from the menu. Antigravity can also activate skills automatically from your prompt. Open sessions may need a new conversation to pick up a newly installed plugin.

### Manual Placement Alternative

Use **either** a manual clone **or** `agy plugin install` for `~/.gemini/config/plugins/minimax-skills`, not both (re-running `agy plugin install` replaces that directory).

- **Global (personal):**
  - macOS / Linux: `git clone https://github.com/MiniMax-AI/skills.git ~/.gemini/config/plugins/minimax-skills`
  - Windows (PowerShell): `git clone https://github.com/MiniMax-AI/skills.git "$env:USERPROFILE\.gemini\config\plugins\minimax-skills"`
- **Project (workspace-scoped, run from the project root):** `git clone https://github.com/MiniMax-AI/skills.git .agents/plugins/minimax-skills`

  A workspace plugin may not appear in `agy plugin list`; it still loads in sessions started in that workspace.

### Updating

- To update a CLI-installed plugin, re-run `agy plugin install https://github.com/MiniMax-AI/skills`. This replaces the installed copy while preserving your enable/disable preference.
- For a manual clone, run `git pull` inside the cloned directory.

### Manage or Uninstall

```bash
agy plugin disable minimax-skills
agy plugin enable minimax-skills
agy plugin uninstall minimax-skills
```

To remove a manual clone (global or workspace), delete that directory directly.

## Option 2: Selective Install via `skills.json`

Use this option if you want to exclude specific skills (such as `buddy-sings`) or invoke skills without a plugin namespace (`/<skill-name>`). It configures the global `~/.gemini/config/skills.json`. If you previously installed via Option 1, remove it first (`agy plugin uninstall minimax-skills`, or delete the manual clone directory).

1. **Clone outside the auto-scanned `plugins/` and `skills/` directories:**
   - macOS / Linux: `git clone https://github.com/MiniMax-AI/skills.git ~/.gemini/config/minimax-skills`
   - Windows (PowerShell): `git clone https://github.com/MiniMax-AI/skills.git "$env:USERPROFILE\.gemini\config\minimax-skills"`

2. **Register in `~/.gemini/config/skills.json`:**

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

   - If `~/.gemini/config/skills.json` already exists, add this object to its `entries` array — do not replace the file.
   - Keep `exclude` inside the `entries[]` object (a top-level `exclude` applies across manifest-discovered locations rather than only this entry).
   - Relative paths resolve from `~/.gemini/config/`.
   - If you clone elsewhere, use an absolute path rather than `~` (on Windows, escape backslashes in JSON, for example `"C:\\Users\\YOUR_USERNAME\\minimax-skills\\skills"`).

3. **Invoking and updating:** In the Antigravity CLI, skills loaded via `skills.json` are un-namespaced and invoked as `/<skill-name>` (for example, `/minimax-pdf`). To update:
   - macOS / Linux: `cd ~/.gemini/config/minimax-skills && git pull`
   - Windows (PowerShell): `git -C "$env:USERPROFILE\.gemini\config\minimax-skills" pull`

   Then run `/skills reload` or start a new Antigravity CLI conversation.

4. **Uninstalling:** Remove the entry from `~/.gemini/config/skills.json` and delete the cloned directory.

## Notes and Known Limitations

- **Choose one installation method** (Option 1 **or** Option 2) to avoid duplicate skill entries.
- **Precedence in `skills.json` mode:** Skills loaded through `skills.json` are not namespaced, so a same-named skill from a higher-priority location replaces them. See [which customization wins](https://antigravity.google/docs/customization-discovery).
- **Large skills:** `android-native-dev` and `fullstack-dev` exceed Antigravity's 24,000-byte preloaded-body limit, so `agy plugin validate` warns about them and the end of those files may require extra reads to reach. See [skill size limits](https://antigravity.google/docs/skills).
- **`buddy-sings`:** Requires an existing Claude Code `/buddy` companion profile in `~/.claude.json` (and caches voice profiles under `~/.claude/`). If you do not have Claude Code pet data, exclude `buddy-sings` via Option 2.
- **Local scope:** Local plugin and `skills.json` installations apply to your local machine and do not carry over to Remote Agents.
