import os
import time
import dotenv
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# uv add langchain_chroma pymupdf

# 1. 환경 설정
dotenv.load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
PDF_FILE_PATH = "전자정부웹사이트UIUX가이드라인.pdf"

# 벡터 저장소를 저장할 루트 폴더
DB_BASE_DIR = "./chroma_db"

# PDF 파일명에서 확장자를 제외한 이름을 가져와 DB 저장 경로로 사용 (예: ./chroma_db/전자정부웹사이트UIUX가이드라인)
file_name = os.path.splitext(os.path.basename(PDF_FILE_PATH))[0]
db_path = os.path.join(DB_BASE_DIR, file_name)

# 2. BGE-M3 임베딩 모델 설정
print("1️⃣ 임베딩 모델(BGE-M3)을 불러오는 중...")
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3",
    model_kwargs={'device': 'cpu'},
    encode_kwargs={'normalize_embeddings': True}
)

# 3. 벡터 DB 로드 또는 생성
if os.path.exists(db_path):
    print(f"2️⃣ 기존에 저장된 지식 창고를 발견했습니다! (경로: {db_path})")
    print("   -> 임베딩 과정을 건너뛰고 바로 연결합니다.")
    vectorstore = Chroma(
        persist_directory=db_path, 
        embedding_function=embeddings
    )
else:
    print(f"2️⃣ 새로운 문서입니다. 지식 창고를 생성합니다... (파일명: {PDF_FILE_PATH})")
    
    if not os.path.exists(PDF_FILE_PATH):
        print(f"❌ 에러: {PDF_FILE_PATH} 파일이 없습니다.")
        exit()

    # 문서 로드 및 분할
    loader = PyMuPDFLoader(PDF_FILE_PATH)
    docs = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=50)
    splits = text_splitter.split_documents(docs)
    splits = [s for s in splits if s.page_content.strip()]
    
    # DB 생성 및 로컬 저장
    vectorstore = Chroma.from_documents(
        documents=splits, 
        embedding=embeddings,
        persist_directory=db_path # 이 경로에 결과를 저장합니다.
    )
    print(f"✅ 지식 창고 생성이 완료되었습니다. (저장 위치: {db_path})")

# 질문을 찾아줄 검색기 설정
retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

# 4. AI 답변 설정 (Groq Llama-3)
llm = ChatGroq(model="llama-3.3-70b-versatile", groq_api_key=GROQ_API_KEY, temperature=0)

template = """다음 문맥(Context)을 바탕으로 질문에 한국어로 답하세요.
문서 내용에 기반하여 정확하게 답변하되, 모르는 내용은 지어내지 마세요.

문맥: {context}

질문: {question}

답변:"""

prompt = ChatPromptTemplate.from_template(template)

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

# RAG 체인 연결
rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt | llm | StrOutputParser()
)

# 5. 실행 루프

print("\n" + "="*50)
print("🤖 PDF Q&A 시스템이 준비되었습니다. (종료: q)")
print("="*50)

while True:
    query = input("\n질문 입력: ")
    if query.lower() == 'q': break
    
    print("🔍 답변 찾는 중...")
    try:
        response = rag_chain.invoke(query)
        print(f"\n[AI 답변]\n{response}")
    except Exception as e:
        print(f"❌ 에러 발생: {e}")