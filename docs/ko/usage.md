---
title: 사용법 및 문제 해결
description: 에이전트를 선택하고, 작업 표시줄 아이콘을 제어하며, 누락된 통합을 진단합니다.
---
## 에이전트 열기

**SUPER + A**를 누르거나 작업 표시줄 로봇을 클릭하거나 앱 실행기에서 에이전트를 선택하세요. 사용할 수 있으면 ARGVUS Ferret이 코딩 에이전트보다 먼저 표시됩니다. Ferret은 `argvus-ferret` 패키지에서 제공되며, 데스크톱 항목도 이 패키지가 관리합니다. `curl`과 `bash`를 사용할 수 있는 경우 Claude Code는 처음 사용할 때 Anthropic 공식 설치 프로그램으로 설치할 수 있습니다. **Esc**를 누르면 실행하거나 다운로드하지 않고 선택기를 닫습니다. 선택기는 사용 가능한 OpenCode 및 Codex 실행 파일을 표시합니다. 선택기는 사용 가능한 OpenCode 및 Codex 실행 파일을 표시합니다.

터미널은 호출자의 작업 디렉토리를 상속합니다; 그래픽 실행은 보통 세션의 홈 디렉토리에서 시작됩니다. 특정 작업 디렉토리가 필요할 때에는 프로젝트 터미널에서 에이전트를 시작하세요.

GTK 선택기에서 Ferret을 선택하면 다른 에이전트와 동일한 중앙 정렬 플로팅 Kitty 프레임(1399 × 920)에서 열립니다. 에이전트 데스크톱 항목 9개는 선택기에 표시되는 것과 같은 브랜드 아이콘을 사용합니다.

## 작업 표시줄 가시성

오른쪽 **제어 센터 > 모양 > 작업 표시줄 > 아이콘 > 선택적 모듈**을 열고, **AI 에이전트**를 켠 다음, **적용**을 클릭하세요. 로봇은 `group/right-2`에 속하며, 서랍이 접혀 있다면 유틸리티 그룹을 확장하세요. 기본 설정은 `/taskbar/icons/ai_agents_enabled`이며, 기본값은 true이고, 재생성 시에도 유지됩니다. 아이콘만 제어하며, 바로 가기와 바탕화면 항목은 계속 사용할 수 있습니다. 런타임 가용성으로 인해 활성화된 아이콘이 숨겨질 수 있습니다.

## 진단 명령어

```sh
argvus-ai list
argvus-ai status
argvus-ai status --check
argvus-ai menu
argvus-ai launch opencode
argvus-ai launch codex
argvus-ai launch claude
```
`list`은 설치된 에이전트만 보고합니다. `status`은 Taskbar JSON을 내보내며, `status --check`은 종료 상태를 통해 설치된 메뉴 선택 항목이 있는지 또는 설치 가능한지 보고합니다. Claude를 선택하거나 실행해야만 설치를 시작할 수 있으며, `run-claude`은 내부 터미널 진입점입니다.

단축키가 여전히 이전 조합을 사용한다면, 제어 센터의 키보드 단축키 페이지에서 개인 재정의를 확인하십시오; 패키지 기본값은 이를 덮어쓰지 않습니다. 외형 설정을 적용한 후 로봇이 사라지면, `argvus-appearance`를 업데이트하고 작업 표시줄 설정을 재생성/적용하십시오. 생성된 Taskbar/Lua 파일을 직접 편집하는 것은 피하십시오.

Claude 설치에 실패하면 터미널 오류와 네트워크 연결을 확인한 뒤 Claude를 다시 선택하세요. 공식 설치 프로그램은 사용자 권한으로 실행되어 `claude`를 `~/.local/bin/claude`에 설치합니다. 실행기는 셸 시작 파일을 수정하지 않고 해당 디렉터리를 시작 프로세스의 PATH에 추가합니다. OpenCode와 Codex는 그래픽 세션의 PATH에서 검색되며 셸 별칭이나 대화형 시작 스크립트는 사용하지 않습니다.

[AI Agents](/docs/argvus-ai/)로 돌아갑니다.

에이전트는 ARGVUS 헤더와 풋터가 있는 `ARGVUS AI Agent`라는 제목의 중앙에 떠 있는 Kitty 창에서 열립니다. 에이전트 창을 닫으려면 **Ctrl + E**를 누르십시오. 이 단축키는 프레임에 예약되어 있으며 Esc와 Ctrl+C는 에이전트에서 계속 사용할 수 있습니다.

전용 Kitty 프로필 `ai-agents`는 탭을 숨기고 탭, 분할 및 전체 화면에 대한 상속된 바로가기를 제거합니다. 클립보드 바로가기 Ctrl+Shift+C 및 Ctrl+Shift+V는 계속 사용할 수 있습니다. 생성된 구성은 ARGVUS 캐시 디렉터리 아래의 `kitty-tui/kitty-ai-agents.conf`입니다. 패키지 Hyprland 모듈은 클래스 `argvus-ai`의 창을 1399 × 920 크기로 띄우고 중앙에 배치합니다.

## 에이전트 제거

`argvus-ai list`는 설치된 에이전트를 표시합니다. `argvus-ai uninstall`을 실행해 ARGVUS가 관리하는 Hermes, Cursor CLI 또는 Kimi 설치를 선택하고 제거를 확인하세요. `argvus-ai uninstall hermes`, `argvus-ai uninstall cursor`, `argvus-ai uninstall kimi`처럼 직접 지정할 수도 있습니다. ARGVUS 외부에서 설치한 항목은 변경하지 않습니다. 단, 명시적 Cursor 명령은 `~/.local/bin/agent`가 `~/.local/share/cursor-agent/versions/` 내부를 가리키는 경우에만 기존 Cursor CLI 설치를 인식합니다. Hermes는 공식 제거 도구를 사용합니다. Cursor와 Kimi 실행 파일만 제거하고 사용자 설정, 세션, 자격 증명은 보존합니다.

`argvus-ai list`로 확인하고 `argvus-ai launch gemini` 또는 메뉴에서 실행하세요. Google 인증은 Gemini CLI에서 완료합니다.

GTK 선택기는 에이전트를 격자로 표시합니다. 방향키로 이동하고, `/`로 현재 언어의 이름, 설명 또는 키워드를 검색하며, `Enter`로 실행하고 `Esc`로 닫습니다.

작업 표시줄의 클립보드 또는 AI 에이전트 아이콘을 클릭하면 패널이 열립니다. 같은 아이콘을 다시 클릭하면 닫힙니다.

### TUI

```sh
argvus ai-agents --tui
argvus-ai uninstall --tui
```

터미널 선택기에는 검색 입력란, 개수가 표시된 에이전트 목록, 선택한 에이전트의 설명과 **달리다** 버튼이 있는 세부 정보 패널이 표시됩니다. 화살표 키로 선택을 옮기고, 입력한 텍스트로 목록을 걸러내며, `Enter`로 선택한 에이전트를 실행합니다. 붙여넣은 텍스트는 검색 입력란에 들어갑니다. 마우스로는 에이전트를 클릭해 선택하고, **달리다**를 클릭해 실행하며, 목록 위에서 휠을 돌려 스크롤합니다. `argvus-ai uninstall --tui`에서는 `Enter`가 확인을 묻고 `Esc`가 확인을 취소합니다.
