"""
Lesson 16a: Minimal Single-File Local Korean TTS Basics (Supertonic
ONNX).
"""

from pathlib import Path
import platform
import subprocess
from supertonic import TTS

# ====================================================================
# [61단계] 로컬 한국어 음성 합성(TTS) 최소 구조 체험 (단일 파일)
# - 공용 헬퍼 모듈 없이 supertonic 라이브러리의 기본 API만 직접
#   호출합니다.
# - 사용자가 입력한 문장을 CPU에서 한국어 음성(.wav)으로 바꾸는 가장
#   단순한 구조입니다.
# - 최초 실행 시 약 400MB 모델이 사용자 캐시(~/.cache/supertonic3/)에
#   1회 자동 저장됩니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 54단계: 음식 사진 Vision + Wine Wiki 소믈리에 "
    "챗봇을 완성했음"
)
print(
    "[이번 단계] 61단계: 단일 파일로 input 문장을 로컬 한국어 "
    "음성(.wav)으로 변환"
)
print(
    "[다음 단계] 62단계: 모듈화·텍스트 전처리·예외 처리·속도(RTF) "
    "측정으로 개선"
)
print("=" * 60)

# 1. 저장 폴더 및 출력 파일 경로 준비
output_path = Path("outputs/stage61_korean_base.wav")
output_path.parent.mkdir(parents=True, exist_ok=True)

# 2. 로컬 ONNX TTS 엔진과 기본 화자 스타일("M1") 불러오기
# - 사용 가능한 화자(voice_name): 남성 M1~M5, 여성 F1~F5 (총 10종)
# - 아래 "M1"을 "F1", "M2" 등으로 바꾸면 목소리를 바로 바꿔서 테스트할
#   수 있습니다.
print("\n1) 로컬 한국어 TTS 엔진을 준비하는 중입니다...")
print(
    "   - 지원 화자(voice_name): 남성 M1~M5, 여성 F1~F5 (현재 "
    "기본값: M1)"
)
tts = TTS(auto_download=True)
style = tts.get_voice_style(voice_name="M1")

# 3. 변환할 한국어 문장 입력받기 (Enter만 누르면 기본 문장 사용)
default_text = (
    "안녕하세요! 입력한 문장을 로컬 컴퓨터에서 한국어 음성으로 "
    "바꾸는 기초 실습입니다."
)
user_text = input(
    "\n2) 음성으로 바꿀 한국어 문장을 입력하세요 "
    "(Enter 시 기본 문장): "
).strip()
text = user_text or default_text

# 4. 한국어 음성 합성(lang="ko") 후 .wav 파일로 저장하기
print(f"\n3) 음성 합성 중: {text}")
wav, _ = tts.synthesize(text=text, voice_style=style, lang="ko")
tts.save_audio(wav, str(output_path))

print(f"   -> 저장 완료: {output_path}")

# 5. 추가 패키지 없이 OS 기본 기능으로 바로 재생하기
print("\n4) 생성된 음성을 바로 재생합니다...")
if platform.system() == "Windows":
    # Windows 파이썬 기본 내장 모듈 (별도 창 없이 바로 재생)
    import winsound

    winsound.PlaySound(str(output_path), winsound.SND_FILENAME)
else:
    # Ubuntu 기본 오디오 재생
    subprocess.run(["aplay", "-q", str(output_path)], check=False)
