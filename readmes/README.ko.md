# qu-ai-wei

[简体中文](../README.md) | [English](./README.en.md) | [日本語](./README.ja.md) | 한국어 | [Español](./README.es.md)

> ⚠️ **0.x 개발 버전:** 규칙, 분류, 인터페이스는 계속 바뀔 수 있습니다. [issue](https://github.com/LifelongLazyLearner/qu-ai-wei/issues), [discussion](https://github.com/LifelongLazyLearner/qu-ai-wei/discussions), PR로 의견을 보내 주세요.

qu-ai-wei는 AI 글에서 자주 보이는 증상이 있는 **간체 중국어**를 다듬는 agent skill입니다. 사실, 의미, 근거의 강도, 격식 수준, 원문의 목소리를 유지하면서 문장·문단·장문의 구조까지 다시 구성할 수 있습니다. 이러한 증상은 편집 신호일 뿐 저자 판별 근거가 아닙니다.

README는 여러 언어로 제공되지만, skill 자체는 본문이 간체 중국어인 글을 편집합니다. 필요한 제품명, 기술 용어, 약어와 그 밖의 삽입 용어는 원문 그대로 유지합니다.

## 데모

[중국어 간체 원고 세 편과 각각의 수정본을 비교해 보세요](../README.md#看效果). 마음에 드는 글을 고른 뒤 어느 쪽이 qu-ai-wei를 사용했는지 확인할 수 있습니다. [편집 예시](../references/examples.md)도 참고하세요.

## 설치

Node.js 22.20.0 이상과 npm, Git을 설치한 뒤 프로젝트 폴더에서 다음 명령을 실행하세요.

```bash
npx skills@1.10.1 add https://github.com/LifelongLazyLearner/qu-ai-wei
```

1.10.1은 설치 도구의 버전입니다. 위 명령은 GitHub의 `main` 브랜치에서 스킬을 설치합니다. 업데이트하거나 누락된 파일을 복구하려면 직접 수정한 파일을 백업한 뒤 원래 프로젝트에서 같은 명령을 실행하고 같은 도구를 선택하세요. 전역 설치라면 `-g`를 추가하세요.

특정 [릴리스](https://github.com/LifelongLazyLearner/qu-ai-wei/releases)를 설치하려면 URL 끝에 `/tree/v0.10.0`처럼 태그를 붙이세요. 태그를 고정하면 업데이트해도 해당 버전이 유지됩니다. skills.sh 미리 보기는 늦게 갱신될 수 있습니다. 설치 폴더에 `SKILL.md`, `VERSION`, `references/` 안의 파일 6개와 `agents/openai.yaml`이 있는지 확인하세요. Codex 설치 도구가 하위 폴더를 빠뜨렸다면 릴리스 ZIP 전체를 사용하세요.

## 사용법

설치 후 새 세션을 시작하거나 사용 중인 도구의 안내에 따라 skills를 다시 불러온 뒤 다음과 같이 요청합니다.

```text
qu-ai-wei로 다음 간체 중국어 글의 의미와 말투를 살려 자연스럽게 다듬어 주세요. 최종 본문만 출력해 주세요.

[여기에 간체 중국어 텍스트 붙여넣기]
```

위 요청은 안전하게 수정할 수 있으면 최종 본문만 반환합니다. 마지막 문장을 빼면 기본 모드로 작동합니다. 기본 모드에서는 편집 권한과 보호 대상을 확인한 뒤 최종본과 짧은 다듬기 보고서를 제공합니다. 다시 쓰기·편집·윤문·AI 티 제거 또는 이 skill 사용을 명시적으로 요청하면 사람이 쓴 글도 편집할 수 있습니다. 편집 지시 없이 텍스트만 제공된 경우에만 사람의 목소리를 보호하기 위해 중단합니다. 원문이 이미 자연스러우면 억지로 바꾸지 않습니다.

## 최종본만 받기

더 큰 워크플로의 한 단계로 사용할 때는 embedded mode를 요청하세요.

```text
qu-ai-wei로 다음 PR 설명을 수정하고 최종 본문만 출력해 주세요.

[여기에 간체 중국어 텍스트 붙여넣기]
```

embedded mode에서도 내부 검사는 그대로 실행됩니다. 안전하게 수정할 수 있을 때만 최종본을 반환합니다. 권한이나 필요한 정보가 부족하면 원문을 반환하거나 질문하고, 처리할 수 없는 이유를 알립니다. 파일 쓰기, commit, 게시 또는 전송 권한이 새로 생기지 않습니다.

## 범위

번역이나 처음부터 새로 쓰기, 원문에 없는 의견이나 세부 정보 추가, 사람이 가진 고유한 문체 변경, AI 사용 규정 우회에는 사용할 수 없습니다.

전체 실행 규칙은 [SKILL.md](../SKILL.md)를 참고하세요. [humanizer](https://github.com/blader/humanizer)에서 방법론적 영감을 받았으며, 중국어 번역투 규칙은 [yage.ai](https://yage.ai/share/ai-chinese-translationese-20260418.html)를 참고했습니다. [MIT License](../LICENSE)로 배포됩니다.
