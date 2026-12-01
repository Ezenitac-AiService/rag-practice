"""Tests for 2-way Vision helpers in rag_helpers/llm_provider.py."""

import base64
import io
from pathlib import Path
from PIL import Image
import pytest

from rag_helpers.llm_provider import (
    DEFAULT_GROQ_VISION_MODEL,
    DEFAULT_OLLAMA_VISION_MODEL,
    invoke_vision_with_fallback,
    prepare_image_data_uri,
)

FIXTURES_DIR = Path(__file__).parent / "fixtures"


def test_vision_model_defaults_match_specification():
    """Vision defaults must target qwen/qwen3.8-27b primary and gemma4:e4b fallback."""
    assert DEFAULT_GROQ_VISION_MODEL == "qwen/qwen3.8-27b"
    assert DEFAULT_OLLAMA_VISION_MODEL == "gemma4:e4b"


def test_prepare_image_data_uri_resizes_oversized_images():
    """Images larger than max_dimension (1024px) must be downscaled to JPEG data URI."""
    raw_bytes = (FIXTURES_DIR / "sample_steak.png").read_bytes()
    data_uri = prepare_image_data_uri(raw_bytes, max_dimension=1024)

    assert data_uri.startswith("data:image/jpeg;base64,")
    encoded = data_uri.split(",", 1)[1]
    decoded = base64.b64decode(encoded)
    with Image.open(io.BytesIO(decoded)) as resized:
        assert max(resized.size) <= 1024


def test_prepare_image_data_uri_rejects_invalid_bytes():
    """Invalid image bytes must raise a clear ValueError in Korean."""
    with pytest.raises(ValueError):
        prepare_image_data_uri(b"not an image")


def test_invoke_vision_with_fallback_requires_valid_provider_mode():
    """Invalid provider_mode must raise ValueError before invoking any Vision endpoint."""
    raw_bytes = (FIXTURES_DIR / "sample_non_food.png").read_bytes()
    with pytest.raises(ValueError):
        invoke_vision_with_fallback("Describe this image", raw_bytes, provider_mode="invalid")
