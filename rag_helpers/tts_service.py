"""Local CPU-friendly Korean TTS helpers using Supertonic ONNX for Stages 16-18."""

from dataclasses import dataclass
import io
import re
import wave
import numpy as np
from supertonic import TTS

MAX_TTS_CHARS = 500
DEFAULT_SAMPLE_RATE = 44100

# ONNX TTS 엔진과 보이스 스타일은 최초 1회만 메모리에 올려 재사용해야 응답 속도가 빠릅니다.
_TTS_ENGINE: TTS | None = None
_VOICE_STYLES: dict[str, object] = {}


@dataclass(frozen=True)
class SynthesizedSpeech:
    """Result returned by synthesize_korean_speech."""

    sanitized_text: str
    wav_bytes: bytes
    sample_rate: int
    duration_seconds: float


def _get_tts_engine() -> TTS:
    """Lazily initialize and cache the local Supertonic ONNX TTS engine."""
    global _TTS_ENGINE
    if _TTS_ENGINE is None:
        _TTS_ENGINE = TTS(auto_download=True)
    return _TTS_ENGINE


def sanitize_text_for_tts(text: str, *, max_chars: int = MAX_TTS_CHARS) -> str:
    """Strip Markdown, URLs, and citation brackets, and truncate at sentence boundaries <= max_chars."""
    if not text or not text.strip():
        raise ValueError("음성으로 변환할 텍스트가 비어 있습니다.")

    cleaned = text
    # 마크다운 링크 [표시문구](URL)는 표시문구만 남깁니다.
    cleaned = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1", cleaned)
    # 일반 URL 및 출처 번호 대괄호([1], [2])를 제거합니다.
    cleaned = re.sub(r"https?://\S+", "", cleaned)
    cleaned = re.sub(r"\[\s*\d+\s*\]", "", cleaned)
    # 마크다운 서식 기호(#, *, _, `, >)를 제거합니다.
    cleaned = re.sub(r"[#*_`>~]+", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()

    # 한글·영문·숫자가 하나도 없이 문장부호만 남았다면 합성하지 않습니다.
    if not re.search(r"[0-9A-Za-z가-힣]", cleaned):
        raise ValueError("문장부호만 있는 텍스트는 음성으로 합성할 수 없습니다.")

    if len(cleaned) <= max_chars:
        return cleaned

    # 최대 길이를 넘기면 문장 끝(., !, ?) 기준으로 자연스럽게 잘라 줍니다.
    candidate = cleaned[:max_chars]
    last_end = max(candidate.rfind("."), candidate.rfind("!"), candidate.rfind("?"))
    if last_end > max_chars // 3:
        return candidate[: last_end + 1].strip()
    return candidate.strip()


def _waveform_to_wav_bytes(wav_array: np.ndarray, sample_rate: int) -> bytes:
    """Convert float/int NumPy waveform into 16-bit mono RIFF/WAVE bytes."""
    mono = np.squeeze(np.asarray(wav_array, dtype=np.float32))
    if mono.ndim > 1:
        mono = mono[0]
    clipped = np.clip(mono, -1.0, 1.0)
    pcm16 = (clipped * 32767.0).astype(np.int16)

    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(pcm16.tobytes())
    return buffer.getvalue()


def synthesize_korean_speech(
    text: str,
    *,
    voice_name: str = "M1",
    speed: float = 1.0,
    total_steps: int = 5,
    max_chars: int = MAX_TTS_CHARS,
) -> SynthesizedSpeech:
    """Synthesize Korean speech locally on CPU via Supertonic ONNX and return WAV bytes."""
    sanitized = sanitize_text_for_tts(text, max_chars=max_chars)
    engine = _get_tts_engine()
    if voice_name not in _VOICE_STYLES:
        _VOICE_STYLES[voice_name] = engine.get_voice_style(voice_name=voice_name)
    style = _VOICE_STYLES[voice_name]
    wav, duration = engine.synthesize(
        text=sanitized,
        voice_style=style,
        total_steps=total_steps,
        speed=speed,
        lang="ko",
    )
    sample_rate = int(getattr(engine, "sample_rate", DEFAULT_SAMPLE_RATE))
    # numpy scalar/array duration을 float로 안전하게 변환합니다.
    duration_sec = float(np.asarray(duration).item())
    wav_bytes = _waveform_to_wav_bytes(wav, sample_rate)
    return SynthesizedSpeech(
        sanitized_text=sanitized,
        wav_bytes=wav_bytes,
        sample_rate=sample_rate,
        duration_seconds=duration_sec,
    )
