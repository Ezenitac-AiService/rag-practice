# RAG를 위한 준비

# ollama에 bge-m3 모델 설치
# 몇번을 요청하더라도, 내 시스템에서 처리 => 비용 없음

# 답변을 생성할 LLM 모델
# groq api를 이용한 free api key 발급

# 파이썬 환경 설정 uv 이용

# uv 설치
# powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# uv에서 사용할 파이썬 설치
# uv pytohn install 3.12

# 가상 환경을 uv로 생성
# uv venv

# 가상 환경에서 사용할 패키지 관리 파일 생성하기
# uv init

# 작업 폴더를 git 저장소로 초기화

# 라이브러리 설치
# ud add 라이브러리이름
# uv add python-dotenv

import dotenv
import os

import pandas as pd
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# uv add pandas langchain-huggingface langchain-community langchain-groq faiss-cpu

dotenv.load_dotenv('.env')
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
