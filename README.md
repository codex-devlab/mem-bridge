# mem-bridge

A Claude Code plugin that connects coding agents to [claude-mem](https://github.com/thedotmack/claude-mem) by watching their session files. Unofficial; not affiliated with claude-mem.

Supported: [omp (Oh My Pi)](https://github.com/can1357/oh-my-pi).

## Install

```
/plugin marketplace add codex-devlab/mem-bridge
/plugin install mem-bridge@mem-bridge
```

Then ask Claude to "connect omp to claude-mem". Installing the plugin alone changes nothing.

Requirements: claude-mem plugin, `bun`, `python3`. Tested on macOS with claude-mem 13.12.4 and omp 19.3.0.

## Privacy

claude-mem summarises recorded content with its configured provider. If that is a cloud model, content from a local-model session is sent to it.

## Limits

- Connecting or disconnecting restarts the claude-mem worker.
- Agent sessions already open during a restart may lose their working directory. Start a new one.
- Up to four content blocks per assistant message are checked for tool calls.

## 한국어

`claude-mem` 이 지원하지 않는 에이전트의 대화를 `claude-mem` 에 저장하는 플러그인. 설치 후 Claude 에게 "omp 연결해" 라고 요청한다.
로컬 모델로 작업해도 기록 요약은 `claude-mem` 설정의 모델이 하므로 내용이 클라우드로 나갈 수 있다.

## License

MIT
