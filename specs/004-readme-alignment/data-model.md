# Data Model & Guide Schema: README & `docs/`

**Feature**: `004-readme-alignment`  
**Date**: 2026-12-02

## 1. Standard Structure for `docs/11_*.md` – `docs/64_*.md`

Each of the 24 lesson guides follows this 8-section Korean structure:

1. **Header**: `# NN. <Title>` + `실습 파일: \`NN_*.py\`` + `사용 자료` (if applicable)
2. `## 앞 단계에서 이어받는 것`: Recap + relative link to previous guide (`[NN](../docs/...)` or `[NN](NN_....md)`)
3. `## 학습 목표`: 2–4 concise bullet points
4. `## 사전 준비`: Required `.env` / Ollama model / local data or sample paths
5. `## 개념 설명`: Plain-language definitions + ASCII pipeline/flow diagram
6. `## 단계별 실습`: Exact `uv run ...` command + verification checklist table (`확인 | 방법`)
7. `## 이번 단계의 한계 → 다음 단계`: Limitation table (`겪는 한계 | 다음 해결`) + `**다음 교안:** [제목](파일명.md)`
8. `## 확인 문제와 응용 과제` + `## 문제 해결`: 2–4 self-check exercises + `증상 | 조치` troubleshooting table

## 2. Structure for `docs/00_설치와_환경점검.md`

1. `# 00. 설치와 환경 점검`
2. `## 학습 목표`
3. `## 사전 준비` (Windows 10 i7-4770/16GB/GTX 960 2GB VRAM + Ubuntu 26.10 hardware criteria)
4. `## 1) uv 프로젝트 준비` (`uv sync` vs `uv init --python 3.12` + `uv add`)
5. `## 2) 2-way LLM 설정 (.env 및 Ollama)` (all 6 environment variables + `ollama pull gemma4:e4b`)
6. `## 3) 최초 실행 시 자동 다운로드 모델 안내` (`BAAI/bge-m3` ~2.2GB, `Supertonic` ONNX ~400MB)
7. `## 4) 실행 확인 및 문제 해결`
