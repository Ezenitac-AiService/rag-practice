"""
Lesson 16b: Modular Korean TTS with Sanitization, Caching, and RTF
Measurement.
"""

from pathlib import Path
import time

from rag_helpers.tts_service import (
    sanitize_text_for_tts,
    synthesize_korean_speech,
)

# ====================================================================
# [62단계] 로컬 한국어 음성 합성(TTS) 모듈화 및 안정화 - 챗봇 연동을
# 위한 개선
# - 61단계에서는 단일 파일로 기본 합성을 체험했지만, 챗봇에 바로
#   연결하려면
# 1) 마크다운/URL/출처 번호 제거, 2) 빈 문자열/문장부호 예외 처리, 3)
# 모델 캐싱이 필요합니다.
# - 이번 단계에서는 rag_helpers/tts_service.py를 통해 실무형 구조와
#   속도(RTF)를 확인합니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 61단계: 단일 파일로 input 문장을 로컬 한국어 "
    "음성으로 변환해 보았음"
)
print(
    "[이번 단계] 62단계: 모듈화·텍스트 전처리·예외 처리 및 속도(RTF) "
    "측정 실습"
)
print(
    "[다음 단계] 63단계: 기본 Streamlit 웹 챗봇에 자동 음성 답변 "
    "토글과 오디오 플레이어 연결"
)
print("=" * 60)

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_WAV = OUTPUT_DIR / "stage62_korean_sample.wav"

# 0) 마크다운 기호(**), URL, 출처 번호([1])가 TTS 전에 어떻게 정제되는지 눈으로 확인합니다.
raw_preview = "**[안내]** 전자정부 UI/UX 원칙입니다[1]. 참고: https://example.com"
cleaned_preview = sanitize_text_for_tts(raw_preview)
print("\n0) TTS 입력 텍스트 정제(sanitize_text_for_tts) 확인")
print(f"   - 정제 전: {raw_preview}")
print(f"   - 정제 후: {cleaned_preview}")

sample_text = (
    "안녕하세요! 저는 인터넷 연결이나 유료 클라우드 API 없이 "
    "여러분의 컴퓨터 CPU에서 직접 동작하는 로컬 한국어 음성 "
    "합성기입니다."
)

print(
    "\n1) 로컬 한국어 TTS 모델 로드 및 음성 합성 시작 (최초 실행 시 "
    "모델 다운로드 안내)..."
)
# [새 개념 1] time.perf_counter()로 정밀 실행 시간 측정
# - 실제 오디오 길이(duration_seconds) 대비 생성 시간(elapsed)의 비율인
#   RTF(Real-Time Factor)를 계산합니다. RTF < 1.0이면 실시간보다 빠릅니다.
start = time.perf_counter()
speech = synthesize_korean_speech(
    sample_text,
    voice_name="M1",
    speed=1.0,
)
elapsed = time.perf_counter() - start

# Path.write_bytes(): 음성 바이트 데이터를 .wav 파일로 한 번에 저장합니다.
OUTPUT_WAV.write_bytes(speech.wav_bytes)
rtf = (
    elapsed / speech.duration_seconds
    if speech.duration_seconds > 0 else 0.0
)

print(f"   -> 저장 완료: {OUTPUT_WAV}")
print(
    f"   -> 오디오 길이: {speech.duration_seconds:.2f}초 | 소요 "
    f"시간: {elapsed:.2f}초 (RTF: {rtf:.2f})"
)

print("\n2) 빈 문자열/문장부호만 있는 입력 예외 처리 확인")
for bad_input in ("   ", "... !!! ???"):
    try:
        synthesize_korean_speech(bad_input)
    except ValueError as exc:
        # {bad_input!r}: '!r'은 공백("   ")도 따옴표까지 그대로 보이게
        # 출력하는 f-string 포맷 지정자입니다.
        print(f"   -> 안전하게 거절됨 ({bad_input!r}): {exc}")
