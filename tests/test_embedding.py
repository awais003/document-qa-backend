import pytest
from unittest.mock import patch, MagicMock
from app.adapters.huggingface_adapter import HuggingfaceAdapter

@patch('app.adapters.huggingface_adapter.os.getenv')
@patch('app.adapters.huggingface_adapter.HuggingFaceEmbeddings')
def test_embed_documents(mock_hf_embeddings_class, mock_getenv):
    # Setup mock for environment variables
    def mock_getenv_side_effect(key):
        if key == "EMBEDDING_MODEL_NAME":
            return "test-model"
        if key == "HUGGINGFACE_API_KEY":
            return "test-api-key"
        return None
    mock_getenv.side_effect = mock_getenv_side_effect

    # Setup mock for HuggingFaceEmbeddings instance
    mock_hf_instance = MagicMock()
    mock_hf_instance.embed_documents.return_value = [[0.1, 0.2], [0.3, 0.4]]
    mock_hf_embeddings_class.return_value = mock_hf_instance

    # Initialize adapter
    adapter = HuggingfaceAdapter()

    # Test embed_documents
    texts = ["hello", "world"]
    result = adapter.embed_documents(texts)

    # Assertions
    mock_hf_embeddings_class.assert_called_once_with(
        model_name="test-model",
        api_key="test-api-key",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )
    mock_hf_instance.embed_documents.assert_called_once_with(texts)
    assert result == [[0.1, 0.2], [0.3, 0.4]]

@patch('app.adapters.huggingface_adapter.os.getenv')
@patch('app.adapters.huggingface_adapter.HuggingFaceEmbeddings')
def test_embed_query(mock_hf_embeddings_class, mock_getenv):
    # Setup mock for environment variables
    def mock_getenv_side_effect(key):
        if key == "EMBEDDING_MODEL_NAME":
            return "test-model"
        if key == "HUGGINGFACE_API_KEY":
            return "test-api-key"
        return None
    mock_getenv.side_effect = mock_getenv_side_effect

    # Setup mock for HuggingFaceEmbeddings instance
    mock_hf_instance = MagicMock()
    mock_hf_instance.embed_query.return_value = [0.5, 0.6]
    mock_hf_embeddings_class.return_value = mock_hf_instance

    # Initialize adapter
    adapter = HuggingfaceAdapter()

    # Test embed_query
    text = "hello query"
    result = adapter.embed_query(text)

    # Assertions
    mock_hf_instance.embed_query.assert_called_once_with(text)
    assert result == [0.5, 0.6]
