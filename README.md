# mem-bridge

A Claude Code plugin that connects coding agents to [claude-mem](https://github.com/thedotmack/claude-mem) by watching their session files. Unofficial; not affiliated with claude-mem.

Supported: [omp (Oh My Pi)](https://github.com/can1357/oh-my-pi).

## Install

```
/plugin marketplace add codex-devlab/mem-bridge
/plugin install mem-bridge@mem-bridge
```

Then ask Claude to "connect omp to claude-mem". Installing the plugin alone changes nothing.

Requirements: claude-mem plugin, `bun`, `python3`. Tested on macOS with omp 19.3.0 and claude-mem 13.12.4 and 17.20.1.

Check the result with `python3 scripts/verify.py <omp model>`. It can take several minutes with a local model.

## Summarising with a local model

By default claude-mem summarises with Claude. To use Ollama instead, add these to `~/.claude-mem/settings.json` and restart the worker (tested with claude-mem 17.20.1 and `qwen3-vl:8b`):

```json
{
  "CLAUDE_MEM_PROVIDER": "openrouter",
  "CLAUDE_MEM_OPENROUTER_BASE_URL": "http://127.0.0.1:11434/v1/chat/completions",
  "CLAUDE_MEM_OPENROUTER_API_KEY": "ollama",
  "CLAUDE_MEM_OPENROUTER_MODEL": "qwen3-vl:8b",
  "CLAUDE_MEM_OBSERVER_MAX_OUTPUT_TOKENS": "16384",
  "CLAUDE_MEM_QUOTA_FALLBACK_PROVIDER": "off"
}
```

- Output limit: with the default of 4096, the model spent the whole budget on reasoning and nothing was stored.
- Fallback: when the local model failed, claude-mem switched to Claude on its own. `off` stops that.
- claude-mem 17.20.1 also ran other agent CLIs in the background after the worker started. `"CLAUDE_MEM_WORK_VIEW_AUTO_REFRESH": "false"` stopped it here.
- If omp reports the Ollama model as not found on a new install, run `omp models` once.

## Privacy

claude-mem summarises recorded content with its configured provider. If that is a cloud model, content from a local-model session is sent to it.

## Limits

- Connecting or disconnecting restarts the claude-mem worker.
- Agent sessions already open during a restart may lose their working directory. Start a new one.
- Up to four content blocks per assistant message are checked for tool calls.

## 한국어

`claude-mem` 이 지원하지 않는 에이전트의 대화를 `claude-mem` 에 저장하는 플러그인. 설치 후 Claude 에게 "omp 연결해" 라고 요청한다.
로컬 모델로 작업해도 기록 요약은 `claude-mem` 설정의 모델이 하므로 내용이 클라우드로 나갈 수 있다.
요약까지 로컬로 하려면 위의 "Summarising with a local model" 설정을 쓴다. 출력 한도를 올리지 않으면 관측이 저장되지 않을 수 있다.

## License

MIT
