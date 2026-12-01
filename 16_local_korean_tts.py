"""Lesson 16: Local CPU-Friendly Korean TTS Basics (Supertonic ONNX)."""

from pathlib import Path
import time

from rag_helpers.tts_service import synthesize_korean_speech

# ==============================================================================
# [16단계] 로컬 한국어 음성 합성(TTS) 기초 - 클라우드 유료 API 없이 CPU에서 말하기
# - 15단계까지 텍스트와 이미지를 다루는 챗봇을 만들었지만, 답변을 귀로 들을 수는 없었습니다.
# - 이번 단계에서는 Supertonic ONNX 로컬 TTS 엔진을 사용해 CPU에서 한국어 음성을 합성합니다.
# - 최초 실행 시 약 400MB 모델이 사용자 캐시(~/.cache/supertonic3/)에 1회 자동 다운로드됩니다.
# ==============================================================================
print("=" * 60)
print("[이전 단계] 15단계: 음식 사진 Vision + Wine Wiki 소믈리에 챗봇을 완성했음")
print("[이번 단계] 16단계: 로컬 CPU 한국어 TTS(Supertonic ONNX) 단독 음성 합성 실습")
print("[다음 단계] 17단계: 기본 Streamlit 웹 챗봇에 자동 음성 답변 토글과 오디오 플레이어 연결")
print("=" * 60)

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_WAV = OUTPUT_DIR / "stage16_korean_sample.wav"

sample_text = (
    "안녕하세요! 저는 인터넷 연결이나 유료 클라우드 API 없이 "
    "여러분의 컴퓨터 CPU에서 직접 동작하는 로컬 한국어 음성 합성기입니다."
)

print("\n1) 로컬 한국어 TTS 모델 로드 및 음성 합성 시작 (최초 실행 시 모델 다운로드 안내)...")
start = time.perf_counter()
speech = synthesize_korean_speech(sample_text, voice_name="M1", speed=1.0)
elapsed = time.perf_counter() - start

OUTPUT_WAV.write_bytes(speech.wav_bytes)
rtf = elapsed / speech.duration_seconds if speech.duration_seconds > 0 else 0.0

print(f"   -> 저장 완료: {OUTPUT_WAV}")
print(f"   -> 오디오 길이: {speech.duration_seconds:.2f}초 | 소요 시간: {elapsed:.2f}초 (RTF: {rtf:.2f})")

print("\n2) 빈 문자열/문장부호만 있는 입력 예외 처리 확인")
for bad_input in ("   ", "... !!! ???"):
    try:
        synthesize_korean_speech(bad_input)
    except ValueError as exc:
        print(f"   -> 안전하게 거절됨 ({bad_input!r}): {exc}")
