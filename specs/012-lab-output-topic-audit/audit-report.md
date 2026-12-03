# 24-Lab Actual Output vs. Lesson Topic Audit Report

**Feature**: `012-lab-output-topic-audit` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/spec.md)

## Summary

- **Total Labs Audited**: `24 / 24` (`14` CLI + `10` Streamlit via `AppTest`)
- **Initial Audit Results**: `21` `Aligned`, `3` `Gap Found` (`22_pdf_rag.py`, `62_local_korean_tts.py`, plus `docs/12, 22, 23` learner warning notices)
- **Post-Remediation Status**: `24 / 24` `Aligned` / `Resolved` (`0` unresolved gaps)

---

## Audit Records (Steps `11`–`64`)

| Step | Mode | Script | Doc | Expected Topic Signals | Observed Evidence (Summary) | Warnings | Initial Verdict | Gap Type | Post-Fix Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `11` | CLI | `11_settings_and_llm.py` | `docs/11_환경설정과_LLM단독호출.md` | `.env` check, 2-way provider, internal PDF hallucination limit | `LLM_PROVIDER: auto`, `응답 제공자: groq`, internal PDF limit message printed (`rc=0`) | `0` | `Aligned` | `None` | `Aligned` |
| `12` | CLI | `12_chunking.py` | `docs/12_문서로딩과_청킹.md` | 42 pages loaded, 44 chunks, overlap proof on same page | `42페이지`, `44개`, `[청크 39 ↔ 청크 40] (같은 원본 페이지: 38)` overlap printed (`rc=0`) | `0` (Win10 `DeprecationWarning` possible via `PyMuPDFLoader`) | `Gap Found` | `Doc Alignment Gap` | `Resolved` |
| `13` | CLI | `13_embedding.py` | `docs/13_임베딩_벡터변환.md` | `bge-m3` 1024-dim, vector preview, L2 norm `1.0000` | `1024차원`, `[-0.0385, ...]`, `L2 Norm: 1.0000` for 3 sentences (`rc=0`) | `0` | `Aligned` | `None` | `Aligned` |
| `14` | CLI | `14_similarity.py` | `docs/14_코사인유사도_계산.md` | Cosine similarity scores (`-1..+1`), semantic ranking | `[1위] 유사도=0.5806`, `[2위] 0.5580`, `[3위] 0.3796`, `[4위] 0.3107` (`rc=0`) | `0` | `Aligned` | `None` | `Aligned` |
| `15` | CLI | `15_vector_db.py` | `docs/15_FAISS_벡터DB.md` | 50 Excel rows, FAISS save/load, Top-3 retrieval | `총 50건`, `./faiss_car_prices`, Top 3 car prices printed (`rc=0`) | `0` (default) | `Aligned` | `None` | `Aligned` |
| `21` | CLI | `21_tabular_rag.py` | `docs/21_엑셀표_RAG.md` | FAISS retrieval + 2-way LLM answer + out-of-scope refusal | Grounded Hyundai answers + `주어진 문서에서 해당 정보를 찾을 수 없어 모른다.` (`rc=0`) | `0` (default) | `Aligned` | `None` | `Aligned` |
| `22` | CLI | `22_pdf_rag.py` | `docs/22_기본_PDF_RAG.md` | Chroma Q&A + **page source citation** + out-of-scope refusal | Out-of-scope refused & Q&A answered, **but page source citation was missing from output** (`rc=0`) | `0` | `Gap Found` | `Output Gap` + `Doc Alignment Gap` | `Resolved` |
| `23` | CLI | `23_modern_pdf_rag.py` | `docs/23_현대적_마크다운_PDF_RAG.md` | Non-empty `h1/h2/h3` metadata, 33p table comparison, Q&A + refusal | `{'h2': '전자정부웹사이트UI·UX 가이드라인의이해'}`, 33p table `|구분|...|` comparison, Q&A + refusal (`rc=0`) | `0` (`use_ocr=False`) | `Gap Found` (doc note) | `Doc Alignment Gap` | `Resolved` |
| `31` | Streamlit | `31_streamlit_ui_base.py` | `docs/31_Streamlit_웹UI_기초.md` | Echo reply + `session_state` turn count | `**[에코 응답 #1]** 입력하신 문장: ...`, `exc=[]`, `msgs=3` | `0` | `Aligned` | `None` | `Aligned` |
| `32` | Streamlit | `32_streamlit_chatbot.py` | `docs/32_Streamlit_기본_웹챗봇.md` | 2-way LLM reply + multi-turn history | Real Korean LLM reply rendered, `exc=[]`, `msgs=2` | `0` | `Aligned` | `None` | `Aligned` |
| `33` | Streamlit | `33_streamlit_rag_chatbot.py` | `docs/33_Streamlit_PDF_RAG_챗봇.md` | Cached Chroma PDF RAG + `**참고 출처:**` | Grounded UI/UX principles + `**참고 출처:** \`전자정부웹사이트UI·UX 가이드라인의이해\``, `exc=[]` | `0` | `Aligned` | `None` | `Aligned` |
| `34` | Streamlit | `34_web_doc_upload_rag.py` | `docs/34_세션_문서업로드_RAG.md` | Upload prompt/guard + session-isolated FAISS + `**참고 출처:**` | Empty-upload warning verified AND after uploading `sample.txt`, grounded keywords + `**참고 출처:** \`sample.txt\`` rendered (`exc=[]`) | `0` | `Aligned` | `None` | `Aligned` |
| `41` | CLI | `41_category_store_base.py` | `docs/41_영구_카테고리_컬렉션_기초.md` | Collection isolation + duplicate replacement | `policy=1 -> 재적재 후 1, menu=1`, `'policy' 컬렉션 한정 검색 결과 (1건)` (`rc=0`) | `0` | `Aligned` | `None` | `Aligned` |
| `42` | Streamlit | `42_category_rag_chatbot.py` | `docs/42_카테고리_영구_RAG_챗봇.md` | Category management + isolated search + `**참고 출처:**` | Empty-category guard verified AND after uploading `sample.txt` (`카테고리에 저장`), grounded answer + `**참고 출처:** \`sample.md\`, \`sample.txt\`` rendered (`exc=[]`) | `0` | `Aligned` | `None` | `Aligned` |
| `43` | CLI | `43_multiformat_parser_base.py` | `docs/43_다중포맷_문서파싱_기초.md` | 6 formats parsed + `.ppt` binary guidance | `.txt`, `.md`, `.html`, `.pptx` (with speaker notes), `.xlsx`, `.pdf` + `.ppt` guidance (`rc=0`) | `0` | `Aligned` | `None` | `Aligned` |
| `44` | Streamlit | `44_multiformat_rag_chatbot.py` | `docs/44_다중포맷_카테고리_RAG_챗봇.md` | 6-format upload + category RAG + `**참고 출처:**` | Empty-category guard verified AND after uploading `sample.md`, grounded pairing reply + `**참고 출처:** \`sample.md (...)\`` rendered (`exc=[]`) | `0` | `Aligned` | `None` | `Aligned` |
| `51` | CLI | `51_wine_wiki_base.py` | `docs/51_영문위키_교차언어_기초.md` | 12 English Wiki docs + Korean query Top-2 | `12개 문서` + Korean query returned `[Malbec]`, `[Chianti]` (`rc=0`) | `0` | `Aligned` | `None` | `Aligned` |
| `52` | Streamlit | `52_wine_wiki_rag.py` | `docs/52_WineWiki_교차언어_웹RAG.md` | Cross-lingual Korean wine reply + `**참고 Wine Wiki:**` | Initially `./chroma_db_wine` had `0` docs when folder existed; fixed via `ensure_wine_vectorstore_populated` (`797` chunks) -> rendered `**참고 Wine Wiki:** \`Cabernet Sauvignon\`, \`Merlot\`, \`Riesling\`, \`Wine and food pairing\`` (`exc=[]`) | `0` | `Gap Found` | `Output Gap` | `Resolved` |
| `53` | CLI | `53_vision_base.py` | `docs/53_멀티모달_Vision_기초.md` | Image resize/Base64 + 2-way Vision analysis | `groq` Vision identified grilled steak and wine glass (`rc=0`) | `0` | `Aligned` | `None` | `Aligned` |
| `54` | Streamlit | `54_wine_sommelier_vision_rag.py` | `docs/54_음식사진_와인소믈리에_RAG.md` | Food photo upload + Vision dish analysis + Wine Wiki sommelier | Uploaded `sample_food.jpg` + query -> `**사진 분석 결과 (groq):** 그릴 스테이크와 그린 베리` + `Cabernet Sauvignon` + `**참고 Wine Wiki:** ...` (`exc=[]`, fixed empty DB bug via `ensure_wine_vectorstore_populated`) | `0` | `Gap Found` | `Output Gap` | `Resolved` |
| `61` | CLI | `61_local_korean_tts_base.py` | `docs/61_로컬_한국어_TTS_기초.md` | Voice list + local `.wav` synthesis + playback | `outputs/stage61_korean_base.wav` generated & played (`rc=0`) | `0` | `Aligned` | `None` | `Aligned` |
| `62` | CLI | `62_local_korean_tts.py` | `docs/62_로컬_한국어_TTS_모듈화.md` | **`sanitize_text_for_tts` demo**, WAV, RTF, empty/punct rejection | WAV + RTF + rejection printed, **but `sanitize_text_for_tts` before/after demo was missing** (`rc=0`) | `0` | `Gap Found` | `Output Gap` | `Resolved` |
| `63` | Streamlit | `63_voice_chatbot.py` | `docs/63_음성지원_기본_웹챗봇.md` | 2-way LLM text reply + `st.audio` player | Real reply + `audio_count=1` rendered cleanly (`exc=[]`) | `0` | `Aligned` | `None` | `Aligned` |
| `64` | Streamlit | `64_voice_rag_chatbot.py` | `docs/64_음성지원_통합_RAG_챗봇.md` | Dual-mode RAG/Sommelier + `**참고 출처/Wine Wiki:**` + `st.audio` | Mode 1 (`sample.md` + `**참고 출처:**` + `audio_count=1`) & Mode 2 (`와인 소믈리에` + `sample_food.jpg` + `**사진 분석 (groq):**` + `**참고 Wine Wiki:**` + `audio_count=1`) verified (`exc=[]`, fixed empty DB bug via `ensure_wine_vectorstore_populated`) | `0` | `Gap Found` | `Output Gap` | `Resolved` |
