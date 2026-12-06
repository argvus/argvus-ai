---
title: AI 에이전트
description: ARGVUS 바탕화면에서 프로그래밍 에이전트를 엽니다.
---
`argvus-ai`는 **OpenCode**, **OpenAI Codex**, **Claude Code**용 선택적 데스크탑 통합 기능입니다. 공유 GTK 선택기, 애플리케이션 런처 항목, 작업 표시줄 유틸리티 그룹의 로봇 아이콘을 제공합니다. 에이전트는 새로운 ARGVUS 터미널 창에서 실행되며 호출자의 작업 디렉토리를 유지합니다.

선택기는 **SUPER + A**를 눌러 열거나, 작업 표시줄에서 마이크와 오디오 컨트롤 옆의 **nf-md-robot**을 클릭하여 열 수 있습니다. 또한 애플리케이션 런처에서 개별 에이전트를 선택할 수도 있습니다.

Claude Code는 처음 선택할 때 Anthropic 공식 설치 프로그램(`https://claude.ai/install.sh`)으로 설치됩니다. 현재 사용자 권한으로 실행되어 네이티브 실행 파일을 `~/.local/bin/claude`에 설치합니다. 패키지 설치, 상태 확인, 선택기 취소는 다운로드를 실행하지 않습니다. 패키지는 계정, API 키 또는 구독을 설정하지 않습니다. 선택한 에이전트의 인증 안내를 따르세요.

[설치](/docs/argvus-ai/installation/) 및 [사용법 및 문제 해결](/docs/argvus-ai/usage/)를 읽으십시오.

ARGVUS Ferret을 사용할 수 있으면 AI 에이전트 메뉴에서 코딩 에이전트보다 먼저 표시됩니다.

## 언어

더 보기 `ai` 모든 18 카탈로그가 제공됩니다. ARGVUS 인터페이스 언어 및 공유 `argvus i18n` 선택과 영어 fallback. 선택한 인터페이스 언어는 저장됩니다. `ARGVUS_LANGUAGE` 사용자의 `locale.conf`; 체계 지역 Locale는 분리됩니다. 번역은 사용자 구성을 작성하지 않고 데이터로 설치됩니다.

## 지원되는 에이전트

이 통합은 Arch 패키지의 OpenCode, Codex, Qwen Code, Gemini CLI와 Anthropic 공식 설치 프로그램을 통한 Claude Code를 지원합니다. 별도로 설치한 Antigravity, 첫 실행 시 공식 설치 프로그램을 사용하는 Hermes, Cursor CLI, Kimi, 그리고 이 패키지가 의존하는 `argvus-ferret` 패키지로 설치되는 ARGVUS Ferret도 지원합니다. ARGVUS가 관리하는 외부 에이전트의 목록 및 제거 방법은 [사용 안내](usage/)를 참조하세요.

Gemini CLI는 Arch `gemini-cli` 의존성으로 제공되며 `gemini` 명령을 사용할 수 있으면 선택기에 표시됩니다.
