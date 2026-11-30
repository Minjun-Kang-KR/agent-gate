# Agent instructions

- Python 파일을 편집한 뒤 `uv run ruff check --fix`와 `uv run ruff format`을 실행한다.
- 작업을 끝내기 전에 `uv run ruff check`와 `uv run ruff format --check`가 통과해야 한다.
- `# noqa`나 Ruff 설정 변경으로 규칙을 끄지 않는다. 위반은 코드를 고쳐 해결한다.
- 파일은 셸 명령이 아니라 파일 편집 도구로 작성한다.
