"""Tests for local Korean CPU TTS service (rag_helpers/tts_service.py)."""

import time
import pytest

from rag_helpers.tts_service import (
    MAX_TTS_CHARS,
    sanitize_text_for_tts,
    synthesize_korean_speech,
)


def test_sanitize_text_for_tts_strips_markdown_urls_and_citations():
    """Markdown formatting, URLs, and citation brackets must be stripped cleanly."""
    raw = (
        "## 추천 와인\n"
        "**카베르네 소비뇽**은 스테이크와 잘 어울립니다. "
        "자세한 내용은 [위키](https://en.wikipedia.org/wiki/Cabernet_Sauvignon) "
        "및 `참고 출처: [1]`를 보세요. https://example.com/menu"
    )
    cleaned = sanitize_text_for_tts(raw)

    assert "**" not in cleaned
    assert "##" not in cleaned
    assert "https://" not in cleaned
    assert "[1]" not in cleaned
    assert "카베르네 소비뇽" in cleaned
    assert "스테이크" in cleaned


def test_sanitize_text_for_tts_truncates_at_sentence_boundary():
    """Long text must be truncated <= 500 characters at a sentence boundary."""
    long_text = ("스테이크에는 레드 와인이 잘 어울립니다. " * 30).strip()
    cleaned = sanitize_text_for_tts(long_text, max_chars=MAX_TTS_CHARS)

    assert len(cleaned) <= MAX_TTS_CHARS
    assert cleaned.endswith(".")


def test_sanitize_text_for_tts_rejects_empty_or_punctuation_only():
    """Empty or punctuation-only text must raise a clear Korean ValueError."""
    with pytest.raises(ValueError):
        sanitize_text_for_tts("   ")
    with pytest.raises(ValueError):
        sanitize_text_for_tts("... !!! ??? ---")


def test_synthesize_korean_speech_produces_valid_wav_within_rtf():
    """Local Supertonic CPU synthesis must produce valid RIFF/WAVE bytes with RTF < 1.0."""
    # 첫 실행 시 모델 로드/캐싱이 발생할 수 있으므로 워밍업 후 실제 합성 속도를 측정합니다.
    warmup = synthesize_korean_speech("안녕하세요.")
    assert warmup.wav_bytes[:4] == b"RIFF"

    start = time.perf_counter()
    speech = synthesize_korean_speech(
        "안녕하세요! 저는 인터넷 연결이나 유료 클라우드 API 없이 여러분의 컴퓨터 CPU에서 직접 동작하는 로컬 한국어 음성 합성기입니다."
    )
    elapsed = time.perf_counter() - start

    assert speech.wav_bytes[:4] == b"RIFF"
    assert b"WAVE" in speech.wav_bytes[:16]
    assert speech.sample_rate > 0
    assert speech.duration_seconds > 0.5
    rtf = elapsed / speech.duration_seconds
    assert rtf < 1.0, f"CPU RTF가 1.0 이상입니다: {rtf:.2f}"
