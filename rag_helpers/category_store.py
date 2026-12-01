"""Persistent Chroma category/collection management for Stages 12-13 and 18."""

import hashlib
import json
from pathlib import Path
import re
from typing import Any
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

REGISTRY_FILENAME = "categories.json"


def sanitize_collection_name(category_name: str) -> str:
    """Map an arbitrary Korean/English category name to a valid Chroma collection name."""
    cleaned = category_name.strip()
    if not cleaned:
        raise ValueError("카테고리 이름은 비어 있을 수 없습니다.")
    # Chroma 컬렉션 이름은 영문자/숫자/밑줄/하이픈(3~63자)만 허용하므로,
    # 한글 카테고리명도 안전하게 고유 이름으로 변환하기 위해 짧은 SHA-1 해시를 결합합니다.
    ascii_slug = re.sub(r"[^a-zA-Z0-9_-]+", "_", cleaned).strip("_-") or "cat"
    digest = hashlib.sha1(cleaned.encode("utf-8")).hexdigest()[:10]
    return f"cat_{ascii_slug[:30]}_{digest}"


class CategoryVectorStore:
    """Manage named persistent document categories backed by Chroma."""

    def __init__(self, persist_directory: str | Path, embeddings: Embeddings) -> None:
        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)
        self.embeddings = embeddings
        self._registry_path = self.persist_directory / REGISTRY_FILENAME
        self._registry: dict[str, str] = self._load_registry()

    def _load_registry(self) -> dict[str, str]:
        if self._registry_path.exists():
            data = json.loads(self._registry_path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return {str(k): str(v) for k, v in data.items()}
        return {}

    def _save_registry(self) -> None:
        self._registry_path.write_text(
            json.dumps(self._registry, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def _get_vectorstore(self, category_name: str) -> Chroma:
        collection_name = self.create_category(category_name)
        return Chroma(
            collection_name=collection_name,
            embedding_function=self.embeddings,
            persist_directory=str(self.persist_directory),
        )

    def list_categories(self) -> list[str]:
        """Return sorted list of registered category names."""
        return sorted(self._registry.keys())

    def create_category(self, category_name: str) -> str:
        """Create or select a named category and return its Chroma collection name."""
        clean_name = category_name.strip()
        if not clean_name:
            raise ValueError("카테고리 이름을 입력해 주세요.")
        if clean_name not in self._registry:
            self._registry[clean_name] = sanitize_collection_name(clean_name)
            self._save_registry()
        return self._registry[clean_name]

    def upsert_document_chunks(
        self,
        category_name: str,
        filename: str,
        chunks: list[Document],
    ) -> int:
        """Replace existing chunks for filename in category_name and add new chunks."""
        clean_category = category_name.strip()
        clean_file = Path(filename).name.strip()
        if not clean_file:
            raise ValueError("파일명이 비어 있습니다.")
        if not chunks:
            return 0

        vectorstore = self._get_vectorstore(clean_category)
        # 같은 카테고리에 동일 파일명이 다시 올라오면 기존 청크를 먼저 삭제해 중복 저장을 막습니다.
        existing = vectorstore.get(where={"source": clean_file})
        existing_ids = existing.get("ids") or []
        if existing_ids:
            vectorstore.delete(ids=existing_ids)

        prepared_docs: list[Document] = []
        for chunk in chunks:
            metadata = dict(chunk.metadata)
            metadata["source"] = clean_file
            metadata["category"] = clean_category
            metadata.setdefault("file_format", Path(clean_file).suffix.lstrip(".").lower() or "txt")
            metadata.setdefault("location", "full")
            prepared_docs.append(Document(page_content=chunk.page_content, metadata=metadata))

        vectorstore.add_documents(prepared_docs)
        return len(prepared_docs)

    def query_category(self, category_name: str, query: str, *, k: int = 4) -> list[Document]:
        """Retrieve top-k chunks scoped strictly to the selected category."""
        clean_category = category_name.strip()
        if clean_category not in self._registry:
            return []
        vectorstore = self._get_vectorstore(clean_category)
        return vectorstore.similarity_search(query, k=k)

    def get_category_stats(self, category_name: str) -> dict[str, Any]:
        """Return chunk count and distinct source filenames for a category."""
        clean_category = category_name.strip()
        if clean_category not in self._registry:
            return {"name": clean_category, "document_count": 0, "sources": []}
        vectorstore = self._get_vectorstore(clean_category)
        data = vectorstore.get(include=["metadatas"])
        metadatas = data.get("metadatas") or []
        sources = sorted({str(m["source"]) for m in metadatas if m and m.get("source")})
        return {
            "name": clean_category,
            "document_count": len(metadatas),
            "sources": sources,
        }
