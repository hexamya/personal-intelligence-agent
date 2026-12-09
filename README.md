# Personal Intelligence Agent

Local-first proactive AI for discovering useful connections, next actions and forgotten ideas in your Notion notes. Built on the Local LLM Lab experiments using Qwen3.5 9B, Ollama, 8K context and non-thinking inference.

## v0.1

- Explicit source page allowlist (up to five), bounded recursive text block retrieval, balanced context selection.
- Structured Persian suggestions with source block IDs, evidence validation, exact-title deduplication and optional feedback memory.
- Dry run by default. Publish creates a separate daily child page; never edits source pages.
- No autonomous tool execution, no paid LLM API, no personal notes in GitHub CI. GitHub tests only synthetic data. The runtime uses the local Ollama endpoint; Notion remains a cloud service.
- Feedback is saved locally using the suggestion ID shown in local output. It is included in later prompts; no model training occurs.

## Local setup

Python 3.11+ and Ollama. Prefer 16 GB or more RAM based on the lab results; exact usage depends on hardware/context. Bind Ollama to localhost, disable cloud features and pull the model:

```bash
OLLAMA_NO_CLOUD=1 ollama serve
# In another terminal:
ollama pull qwen3.5:9b
python -m unittest discover -s tests -v
python agent.py --demo
```

On Windows PowerShell set `$env:OLLAMA_NO_CLOUD="1"` before starting Ollama. If the desktop Ollama instance is already running, configure it instead of starting a second server.

## Notion setup

Create an internal integration at https://www.notion.so/my-integrations. Grant read and insert content capabilities only. Create or select source pages and a separate output parent. Add the connection to each explicitly selected page. Copy their page IDs (UUIDs, not full URLs).

Set environment variables in your local shell or secret store; never commit them. The example file documents variable names but is not auto-loaded.

```bash
export NOTION_TOKEN='your-secret'
export NOTION_SOURCE_PAGE_IDS='source-uuid-1,source-uuid-2'
export NOTION_OUTPUT_PAGE_ID='output-parent-uuid'
export AGENT_TIMEZONE='Asia/Tehran'
python agent.py --show
# Only after reviewing the dry run:
python agent.py --publish --show
# Record feedback:
python agent.py --feedback SUGGESTION_ID accepted
```

PowerShell uses `$env:NOTION_TOKEN=...` etc. State is stored under the user home directory by default, outside the repository. Protect the state file and local backups. Use one scheduled instance at a time; daily title and local state reduce duplicates, but concurrent runs are not transactional. For daily runs configure a local Task Scheduler/cron only after setup and a successful dry run. No real-data execution on GitHub Actions.

## Limitations

Supports text blocks in explicitly selected pages; not databases, attachments, nested child pages, or Notion search. Context cap is character-based, not an exact tokenizer. Valid source IDs do not prove semantic entailment. Feedback and deduplication are heuristic; no automatic semantic ranking yet. Human review is required. Notion API version is pinned to 2025-09-03; live connection has not yet been verified. The synthetic demo requires an actual local Ollama model. Never expose the Ollama server publicly.
