# Data Model & Artifacts: `.env.example` & Release Gates

**Feature**: `008-github-public-release`  
**Date**: 2026-12-02

## 1. `.env.example` Schema (Safe Placeholders Only)

```env
GROQ_API_KEY=your_groq_api_key_here
LLM_PROVIDER=auto
GROQ_MODEL=openai/gpt-oss-120b
GROQ_VISION_MODEL=qwen/qwen3.8-27b
OLLAMA_MODEL=gemma4:e4b
OLLAMA_VISION_MODEL=gemma4:e4b
```

## 2. Pre-Publish Verification Gates

- **History `.env` Check**: `git log --all -- .env` == empty
- **Tracked `.env` Check**: `git ls-files .env` == empty (while local `.env` exists on disk)
- **Blob Size Gate**: `0` blobs >= `104,857,600` bytes (100 MB) in `git rev-list --objects --all`
- **Secret Scan Gate**: `0` matches for real API token patterns across all historical blobs
- **Remote Target**: `https://github.com/Ezenitac-AiService/rag-practice` (public)
