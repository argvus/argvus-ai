---
title: 설치
description: argvus-ai를 설치하고 각 에이전트가 어떻게 제공되는지 이해하세요.
---
## 패키지 설치

ARGVUS 리포지토리가 구성된 Arch Linux에서, argvus-ai가 게시되면 그곳에서:

```sh
sudo pacman -S argvus-ai
```
미발행 로컬 빌드를 위해, `argvus-ai` 소스 저장소에서 `make validate`와 `make build`를 실행한 후, `argvus-ai`에서 나온 `.pkg.tar.zst`를  `build/dist/` `sudo pacman -U /path/to/package.pkg.tar.zst`로 설치합니다. Pacman은 마스터 `argvus` 패키지를 포함한 의존성을 해결할 수 있어야 합니다.

이 패키지에는 `argvus`, `argvus-ferret`, `bash`, `kitty`, `jq`, `curl`, `opencode`, `openai-codex`, `qwen-code`, `gemini-cli`가 필요합니다.

## 데스크톱 통합

업데이트된 `argvus-hyprland` 및 `argvus-shell` 패키지를 사용합니다. Hyprland는 `argvus-ai`에서 제공하는 선택적 Lua 모듈을 로드합니다. 통합 Pacman 훅은 설치 또는 제거 후 표준 시스템 구성을 새로 고칩니다. 사용자 지정 루트 구성이나 자동 다시 로드 비활성화는 명시적 재로드가 필요할 수 있습니다. 기존 개인 단축키 재정의는 여전히 우선권을 가집니다.

업데이트된 `argvus-appearance` 프로젝터는 작업 표시줄 모듈을 유지하며 **제어 센터 > 모양 > 작업 표시줄 > 아이콘 > 선택적 모듈 > AI 에이전트**를 존중합니다. 이 옵션은 기본적으로 활성화되어 있으며, 변경 후 **적용**을 클릭하십시오. 활성화해도 에이전트가 설치되지는 않습니다.

## Claude Code 첫 사용

Claude Code는 처음 선택할 때 Anthropic 공식 설치 프로그램(`https://claude.ai/install.sh`)으로 설치됩니다. 현재 사용자 권한으로 실행되어 네이티브 실행 파일을 `~/.local/bin/claude`에 설치합니다. 패키지 설치, 상태 확인, 선택기 취소는 다운로드를 실행하지 않습니다.

## 제거

```sh
sudo pacman -R argvus-ai
```
사용자 소유 에이전트 데이터, 설정 및 자격 증명은 유지됩니다.

ARGVUS AI 패키지는 패키지 설치 시 외부 에이전트를 설치하지 않습니다. Hermes, Cursor CLI 및 Kimi는 처음 실행 시 설치됩니다. 사용자 데이터는 패키지 외부에 남아 있습니다. 제거 지침은 사용 설명서를 참조하세요.

Arch Extra의 `gemini-cli` 패키지가 `argvus-ai` 의존성으로 설치되므로 npm으로 별도 설치할 필요가 없습니다.
