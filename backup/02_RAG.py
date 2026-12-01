import dotenv
import os
import pandas as pd
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# uv add sentence_transformers openpyxl

# 1. 환경 설정
dotenv.load_dotenv('.env')
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

EXCEL_FILE_PATH = "./car_prices.xlsx"
FAISS_DB_PATH = "./faiss_car_prices"

# 2. 임베딩 모델 설정 (BGE-M3)
print("1️⃣ BGE-M3 임베딩 모델 로드 중...")
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3",
    model_kwargs={'device': 'cpu'},
    encode_kwargs={'normalize_embeddings': True}
)

# 3. 벡터 저장소(FAISS) 로드 또는 생성
if os.path.exists(FAISS_DB_PATH):
    print(f"2️⃣ 기존 저장소 로드: {FAISS_DB_PATH}")
    vectorstore = FAISS.load_local(FAISS_DB_PATH, embeddings, allow_dangerous_deserialization=True)
else:
    print(f"2️⃣ 새 데이터 생성 중: {EXCEL_FILE_PATH}")
    df = pd.read_excel(EXCEL_FILE_PATH)
    df["text"] = df.apply(lambda row: f"{row['제조사']} {row['모델']} 가격은 {row['가격(만원)']}만원입니다.", axis=1)
    
    texts = df["text"].tolist()
    vectorstore = FAISS.from_texts(texts, embeddings)
    vectorstore.save_local(FAISS_DB_PATH)

# 검색기(Retriever) 설정
retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

# 4. LCEL 기반 RAG 체인 구성 (RetrievalQA 대체)
# 1) 언어 모델 설정 (Groq Llama 3.3)
llm = ChatGroq(model="llama-3.3-70b-versatile", groq_api_key=GROQ_API_KEY, temperature=0)

# 2) 프롬프트 템플릿 설정
template = """주어진 자동차 가격 정보를 바탕으로 질문에 답하세요.
정보가 없다면 모른다고 답변하세요. 답변은 한국어로 정중하게 하세요.

정보:
{context}

질문: {question}

답변:"""

prompt = ChatPromptTemplate.from_template(template)

# 3) 검색된 문서를 텍스트로 합치는 함수
def format_docs(docs):
    return "\n".join(doc.page_content for doc in docs)

# 4) 최신 LCEL 체인 연결 (파이프라인)
rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# 5. 실행 및 결과 출력
queries = [
    "현대에서 가장 비싼 자동차는 무엇인가요?",
    "아반떼의 제조사는?",
    "1억 이상하는 모든 자동차 모델을 알려줘?",
    "현대에서 가장 비싼 가격의 모델은?"
]

for query in queries:
    print(f"\n질문: {query}")
    try:
        # 최신 방식의 호출 (.invoke)
        response = rag_chain.invoke(query)
        print(f"답변: {response}")
    except Exception as e:
        print(f"에러: {e}")
