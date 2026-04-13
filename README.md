# WaveMaker Skills

A collection of AI agent skills and a standalone CLI agent for generating WaveMaker React Native markup, design tokens, and model variables from Figma designs, screenshots, or text descriptions.

## Repository Structure

```
wm-skills/
├── app/                  # Standalone CLI generation agent
│   ├── main.py           # Entry point — interactive prompt loop
│   ├── shared.py         # Skill/rule loading, tools, image encoding, config
│   ├── provider_claude.py# Claude (Anthropic API) agentic tool-calling loop
│   ├── prompt.txt        # Example multi-step prompt
│   └── requirements.txt  # Python dependencies
├── skills/               # Agent skills (portable to Cursor / Claude)
│   ├── figma-to-wavemaker/
│   ├── figma-to-design-tokens/
│   ├── figma-to-wm-variables/
│   ├── figma-to-wmx-component/
│   ├── screenshot-to-wavemaker/
│   └── wavemaker-forms/
├── rules/                # Styling rules enforced during generation
│   ├── wavemaker-styling.mdc
│   └── skill-design-principles.mdc
└── output/               # Generated files land here (git-ignored)
```

## Available Skills

| Skill | Description |
|-------|-------------|
| **figma-to-wavemaker** | Convert a Figma design URL into WaveMaker markup, design tokens, and variables. Requires Figma MCP. |
| **figma-to-design-tokens** | Extract design token JSON from a Figma design URL. Requires Figma MCP. |
| **figma-to-wm-variables** | Generate WaveMaker model-variable JSON from a Figma design URL. Requires Figma MCP. |
| **figma-to-wmx-component** | Generate custom WMX (WaveMaker Extension) React Native components from Figma or screenshots. |
| **screenshot-to-wavemaker** | All-in-one: convert any UI screenshot into WaveMaker markup + tokens + variables. No Figma MCP needed. |
| **wavemaker-forms** | WaveMaker Form and Dynamic Form widget system — static forms, dynamic forms, validation, submission. |

Each skill follows a reference-based architecture: a lean `SKILL.md` workflow file plus a `references/` folder with focused supporting docs (widget templates, token schemas, layout rules, etc.).

## How the CLI Agent Works

The `app/` directory contains a standalone CLI agent powered by the Anthropic API (Claude). It runs an interactive loop where you provide prompts and optional images, and Claude autonomously drives multi-step generation using tool calls.

### Flow

1. **Startup** — `main.py` loads styling rules from `rules/`, scans the `skills/` directory to build a skill index, and assembles a system prompt.
2. **Prompt loop** — You enter a text prompt (or a path to a `.txt` file) and optionally paste image paths (png/jpg/gif/webp).
3. **Agentic execution** — The prompt and images are sent to Claude via `provider_claude.py`. Claude decides which skill to use, calls tools in a loop:
   - `load_skill` — reads the full `SKILL.md` for the chosen skill
   - `load_reference` — reads supporting reference docs as needed
   - `write_file` — writes generated markup, tokens, and variables to `output/`
   - `list_output_files` — lists what's been generated so far
4. **Output** — Generated files are written under `output/components/<PageName>/` in this structure:
   ```
   components/<PageName>/
   ├── <PageName>.markup.xml
   ├── tokens/
   │   ├── button/button.json
   │   ├── label/label.json
   │   ├── container/container.json
   │   └── ...
   └── variables.json
   ```
5. **Stats** — After each turn, token usage and cost are printed.

### Setup

```bash
cd app
pip install -r requirements.txt
```

Add your Anthropic API key to the `.env` file in the project root:

```
ANTHROPIC_API_KEY=your-api-key-here
```

A `.env` file is already included with an empty `ANTHROPIC_API_KEY=` — just fill in your key. The agent will exit with an error if this is not set.

### Run

```bash
python app/main.py
```

At the prompt, type text directly or give a path to a `.txt` file. Then paste image paths (one per line, empty line to finish). Type `quit` to exit.

### Configuration

The model and pricing are configured in `shared.py`:

- **Model**: `claude-opus-4-6`
- **Max tokens**: 16,384
- **Supported images**: `.png`, `.jpg`, `.jpeg`, `.gif`, `.webp`

---

## Using Skills in Cursor or Claude Code

The `skills/` folder is portable. You can install these skills into your IDE agent (Cursor or Claude Code) so they are automatically available during development sessions.

### Option 1: Workspace-level (per project)

Copy the `skills/` folder into your project's agent configuration directory:

**For Cursor:**
```bash
cp -r skills/ /path/to/your/project/.cursor/skills/
```

**For Claude Code:**
```bash
cp -r skills/ /path/to/your/project/.claude/skills/
```

Skills placed here are only available when working in that specific project.

### Option 2: Global (all projects)

Copy the skills to your home directory so they're available across every workspace:

**For Cursor:**
```bash
cp -r skills/ ~/.cursor/skills/
```

**For Claude Code:**
```bash
cp -r skills/ ~/.claude/skills/
```

### Option 3: Symlink (stay in sync with this repo)

If you want to keep skills updated as this repo evolves, symlink instead of copying:

**For Cursor (global):**
```bash
ln -s /path/to/wm-skills/skills ~/.cursor/skills
```

**For Claude Code (global):**
```bash
ln -s /path/to/wm-skills/skills ~/.claude/skills
```

For workspace-level symlinks, target `.cursor/skills` or `.claude/skills` inside your project directory instead.

### Installing Rules

The `rules/` folder contains WaveMaker styling rules that enforce correct token usage, layout patterns, and widget defaults. To install:

**For Cursor:**
```bash
cp rules/wavemaker-styling.mdc /path/to/your/project/.cursor/rules/
# or globally:
cp rules/wavemaker-styling.mdc ~/.cursor/rules/
```

**For Claude Code:**
```bash
cp rules/wavemaker-styling.mdc /path/to/your/project/.claude/rules/
```

### Verifying Installation

After copying, your agent should list the skills on startup or when you ask it to describe available skills. Each skill has trigger phrases documented in its `SKILL.md` frontmatter — for example, saying "convert this screenshot to WaveMaker" will trigger `screenshot-to-wavemaker`.

## Skill Structure

Each skill follows a consistent layout:

```
skills/<skill-name>/
├── SKILL.md              # Workflow instructions + trigger phrases (frontmatter)
└── references/           # Supporting reference docs
    ├── widget-templates.md
    ├── token-schema.md
    ├── layout-rules.md
    └── ...
```

- **`SKILL.md`** — Lean workflow file. Contains phased instructions the agent follows step by step. Uses pointers to reference files rather than inlining content, keeping context usage minimal.
- **`references/`** — Focused docs on specific topics (widget defaults, markup examples, foundation tokens, etc.). The agent loads these on demand via tool calls.
