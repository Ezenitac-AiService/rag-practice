# 34. Streamlit 파일 업로드 및 서버 저장 기초

실습 파일: `34_streamlit_file_upload_base.py`, 저장 폴더:
`outputs/stage34_uploads/`

```mermaid
flowchart LR
    A["브라우저 파일 선택 (st.file_uploader)"] --> B["UploadedFile 수신 (name, size, type)"]
    B --> C["파일명 경로 정제 (Path.name)"]
    C --> D["서버 폴더에 바이트 저장 (outputs/stage34_uploads/)"]
    D --> E["저장 파일 목록 확인 및 비우기"]
```

## 앞 단계에서 이어받는 것

[33. Streamlit PDF RAG 챗봇][r1]에서는 이미 저장된 PDF만 검색했습니다.
다음 단계([35. 세션 문서 업로드 RAG](35_세션_문서업로드_RAG.md))에서
사용자가 올린 문서를 RAG에 넣기 전에, 먼저 **브라우저가 보낸 파일을
서버가 받아 저장만 하는 과정**을 독립적으로 익힙니다.

## 학습 목표

- `st.file_uploader`가 돌려주는 `UploadedFile` 객체에서 이름, 바이트
  크기, MIME 형식을 읽는다.
- `Path(raw_name).name`으로 경로 조작 문자를 제거한 뒤
  `outputs/stage34_uploads/`에 안전하게 저장한다.
- 저장된 파일 목록을 확인하고 폴더를 비우는 초기화 흐름을 구현한다.

## 사전 준비

- 별도 API 키나 임베딩 모델 불필요 (오프라인 단독 실행 가능)

## 개념 설명

```text
브라우저 파일 선택 ─▶ uploaded.getvalue() (bytes)
  ─▶ Path(name).name 정제 ─▶ dest_path.write_bytes(...)
```

- **바이트(`bytes`) 수신**: 웹에서 넘어온 파일은 처음에 메모리 속 이진
  데이터(`bytes`)로 도착하며, 이를 디스크에 써야 서버 파일이 됩니다.
- **경로 정제**: 업로드된 파일명 앞의 폴더 경로(`../` 등)를 떼어내야
  지정된 폴더 바깥에 파일이 써지는 사고를 막을 수 있습니다.

## 단계별 실습

```bash
uv run streamlit run 34_streamlit_file_upload_base.py
```

- **파일 선택 & 정보 확인**: `.txt`, `.md`, `.pdf` 파일을 선택했을 때
  파일명·바이트 크기·형식이 표시되는지 확인
- **서버 저장 & 비우기**: `서버 폴더에 저장` 클릭 후 목록에 나타나는지
  확인하고 `저장 폴더 비우기`로 초기화

## 이번 단계의 한계 → 다음 단계

- **파일이 서버에 저장만 되고 아직 내용을 검색해 질문할 수는 없음**:
  업로드한 바이트를 파싱·임베딩해 세션 전용 `FAISS` RAG에 연결

**다음 교안:** [35. 세션 문서 업로드 RAG](35_세션_문서업로드_RAG.md)

## 확인 문제와 응용 과제

1. `outputs/stage34_uploads/` 폴더에 실제로 저장된 파일을 열어 내용이
   원본과 같은지 확인해 보자.
2. `Path(raw_name).name` 대신 `raw_name`을 그대로 쓰면 어떤 보안 문제가
   생길 수 있는지 설명해 보자.

[r1]: 33_Streamlit_PDF_RAG_챗봇.md
