   # Codebase Map: WaveMaker Skills

   ## Overview

   This repository contains a collection of AI agent skills and a standalone CLI agent for generating WaveMaker React Native markup, design tokens, and model variables from Figma designs, screenshots, or text descriptions.

   ## Directory Structure

   ```
   wm-skills/
   ├── app/                              # Standalone CLI generation agent
   │   ├── main.py                       # Entry point - interactive prompt loop
   │   ├── shared.py                     # Shared utilities (skill/rule loading, tools, image encoding, config)
   │   ├── provider_claude.py            # Claude (Anthropic API) agentic tool-calling loop
   │   ├── provider_gemini.py            # Gemini (Google API) agentic tool-calling loop
   │   ├── prompt.txt                    # Example multi-step prompt
   │   ├── requirements.txt              # Python dependencies
   │   ├── rules/                        # Styling rules enforced during generation
   │   │   ├── skill-design-principles.mdc
   │   │   └── wavemaker-styling.mdc
   │   ├── skills/                       # Agent skills (portable to Cursor / Claude)
   │   │   ├── figma-to-design-tokens/   # Extract design token JSON from Figma
   │   │   ├── figma-to-wavemaker/       # Convert Figma design to WaveMaker markup + tokens + variables
   │   │   ├── figma-to-wm-variables/    # Generate WaveMaker model-variable JSON from Figma
   │   │   ├── figma-to-wmx-component/   # Generate custom WMX React Native components
   │   │   ├── screenshot-to-wavemaker/  # Convert UI screenshots to WaveMaker markup + tokens + variables
   │   │   └── wavemaker-forms/          # WaveMaker Form and Dynamic Form widget system
   │   ├── output/                       # Generated files (git-ignored)
   │   │   └── components/               # Generated component output
   │   ├── output-arch/                  # Archived output (git-ignored)
   │   ├── output-cabapp/                # CAB app output (git-ignored)
   │   ├── output-cabapp-gemini/         # CAB app Gemini output (git-ignored)
   │   ├── output-claude/                # Claude-specific output (git-ignored)
   │   ├── output-settings/              # Settings output (git-ignored)
   │   ├── output-super-gemini/          # Super Gemini output (git-ignored)
   │   └── output-supermoney-opus/       # SuperMoney Opus output (git-ignored)
   ├── design-tokens/                    # Design token overrides
   │   └── overrides/
   │       ├── components/               # Component-level token overrides
   │       └── global/                   # Global token overrides
   ├── .env                              # Environment variables (API keys)
   ├── .gitignore                        # Git ignore rules
   └── README.md                         # Project documentation
   ```

   ## Core Components

   ### CLI Agent (`app/`)

   #### Entry Point
   - **`main.py`** - Interactive CLI that runs the generation agent
   - Loads styling rules and skill index
   - Builds system prompt
   - Runs interactive prompt loop
   - Supports both Claude and Gemini providers
   - Displays token usage and cost statistics

   #### Shared Utilities
   - **`shared.py`** - Core shared functionality
   - Skill and rule loading
   - Tool definitions for agent
   - Image encoding for vision models
   - Configuration management
   - Output directory management

   #### Provider Implementations
   - **`provider_claude.py`** - Anthropic Claude API integration
   - Agentic tool-calling loop
   - Skill execution
   - Reference document loading
   - File writing capabilities
   
   - **`provider_gemini.py`** - Google Gemini API integration
   - Similar agentic capabilities to Claude provider
   - Gemini-specific API handling

   ### Skills (`app/skills/`)

   Each skill follows a reference-based architecture:
   - **`SKILL.md`** - Lean workflow file with phased instructions
   - **`references/`** - Supporting reference docs loaded on demand

   #### Available Skills

   1. **`figma-to-design-tokens/`**
      - Purpose: Extract design token JSON from Figma design URL
      - Requires: Figma MCP
      - Output: Design token JSON files

   2. **`figma-to-wavemaker/`**
      - Purpose: Convert Figma design to WaveMaker markup, design tokens, and variables
      - Requires: Figma MCP
      - References:
      - `advanced-widgets.md` - Complex widget patterns
      - `components-list.md` - Available components
      - `container-system.md` - Container layout system
      - `foundation-tokens.md` - Base design tokens
      - `interaction-patterns.md` - User interaction patterns
      - `layout-rules.md` - Layout guidelines
      - `markup-examples.md` - Markup code examples
      - `styling-system.md` - Styling architecture
      - `token-schema.md` - Token JSON schema
      - `variable-schema.md` - Variable JSON schema
      - `widget-defaults.md` - Default widget properties
      - `widget-templates.md` - Widget templates

   3. **`figma-to-wm-variables/`**
      - Purpose: Generate WaveMaker model-variable JSON from Figma
      - Requires: Figma MCP
      - Output: Model variable definitions

   4. **`figma-to-wmx-component/`**
      - Purpose: Generate custom WMX (WaveMaker Extension) React Native components
      - Input: Figma designs or screenshots
      - Output: Custom React Native components

   5. **`screenshot-to-wavemaker/`**
      - Purpose: All-in-one conversion of UI screenshots to WaveMaker markup + tokens + variables
      - Requires: No Figma MCP (uses vision models)
      - References: Similar structure to figma-to-wavemaker with screenshot-specific adaptations

   6. **`wavemaker-forms/`**
      - Purpose: WaveMaker Form and Dynamic Form widget system
      - Capabilities: Static forms, dynamic forms, validation, submission
      - References:
      - `form-architecture.md` - Form system architecture
      - `form-markup-examples.md` - Form markup examples
      - `form-token-schema.md` - Form token schema

   ### Rules (`app/rules/`)

   - **`skill-design-principles.mdc`** - General principles for skill design
   - **`wavemaker-styling.mdc`** - WaveMaker-specific styling rules
   - Token usage guidelines
   - Layout patterns
   - Widget defaults
   - Best practices

   ### Design Tokens (`design-tokens/`)

   - **`overrides/`** - Token override system
   - `components/` - Component-specific token overrides
   - `global/` - Global token overrides

   ## Output Structure

   Generated files are written to `output/components/<PageName>/`:

   ```
   components/<PageName>/
   ├── <PageName>.markup.xml       # WaveMaker markup
   ├── tokens/                      # Design tokens
   │   ├── button/button.json
   │   ├── label/label.json
   │   ├── container/container.json
   │   └── ...
   └── variables.json               # Model variables
   ```

   ## Configuration

   ### Environment Variables (`.env`)
   - `ANTHROPIC_API_KEY` - Anthropic API key for Claude
   - `GEMINI_API_KEY` - Google API key for Gemini
   - `PROVIDER` - Select provider (claude or gemini, default: claude)

   ### Model Configuration (in `shared.py`)
   - **Claude Model**: `claude-opus-4-6`
   - **Max Tokens**: 16,384
   - **Supported Images**: `.png`, `.jpg`, `.jpeg`, `.gif`, `.webp`

   ## Workflow

   ### CLI Agent Flow

   1. **Startup**
      - Load styling rules from `rules/`
      - Scan `skills/` directory to build skill index
      - Assemble system prompt

   2. **Prompt Loop**
      - User enters text prompt or path to `.txt` file
      - User optionally pastes image paths
      - Send to provider (Claude or Gemini)

   3. **Agentic Execution**
      - Provider decides which skill to use
      - Calls tools in a loop:
      - `load_skill` - Read full SKILL.md
      - `load_reference` - Read supporting docs as needed
      - `write_file` - Write generated content to output
      - `list_output_files` - List generated files

   4. **Output**
      - Files written to `output/` directory
      - Statistics displayed (token usage, cost, time)

   ### Using Skills in IDE Agents

   Skills can be installed in Cursor or Claude Code:

   **Workspace-level:**
   - Cursor: `skills/` → `.cursor/skills/`
   - Claude Code: `skills/` → `.claude/skills/`

   **Global:**
   - Cursor: `skills/` → `~/.cursor/skills/`
   - Claude Code: `skills/` → `~/.claude/skills/`

   **Symlink (for sync):**
   - Cursor: `ln -s /path/to/wm-skills/skills ~/.cursor/skills`
   - Claude Code: `ln -s /path/to/wm-skills/skills ~/.claude/skills`

   ## Key Technologies

   - **Python 3** - CLI agent implementation
   - **Anthropic API** - Claude AI provider
   - **Google API** - Gemini AI provider
   - **Figma MCP** - Figma integration for design extraction
   - **WaveMaker** - Target platform for generated markup
   - **React Native** - Component framework for WMX components

   ## Dependencies

   See `app/requirements.txt`:
   - `python-dotenv` - Environment variable management
   - `anthropic` - Anthropic API client
   - Additional dependencies for image processing and API calls

   ## Development Notes

   - Skills are designed to be portable between this CLI agent and IDE agents (Cursor, Claude Code)
   - Reference-based architecture keeps context usage minimal
   - Skills use trigger phrases in SKILL.md frontmatter for activation
   - Rules enforce consistent styling and best practices
   - Output directories are git-ignored to avoid committing generated content
