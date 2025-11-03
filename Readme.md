# Semantic Search API

A FastAPI-based semantic search service that uses CLIP embeddings and Pinecone vector database to retrieve relevant URLs based on text queries.

## Features

- Text-based semantic search using OpenAI's CLIP model
- Vector similarity search via Pinecone
- RESTful API endpoints
- Fast and efficient embedding generation

## Architecture

The application consists of three main components:

1. **FastAPI Server** (`main.py`) - Handles HTTP requests
2. **Configuration** (`config.py`) - Initializes CLIP model and Pinecone client
3. **Utilities** (`utils.py`) - Embedding generation and vector search logic

## Prerequisites

- Python 3.8+
- Pinecone account and API key
- CUDA-compatible GPU (optional, for faster inference)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd <project-directory>
```

2. Install dependencies:
```bash
pip install fastapi uvicorn transformers torch pinecone-client python-dotenv
```

3. Create a `.env` file in the project root:
```env
PINECONE_API_KEY=your_pinecone_api_key_here
```

## Project Structure

```
.
├── main.py           # FastAPI application
├── config.py         # Model and Pinecone configuration
├── utils.py          # Utility functions
├── .env              # Environment variables
└── README.md         # This file
```

## Configuration

### config.py

- **Model**: `openai/clip-vit-base-patch32`
- **Index Host**: Update `INDEX_HOST` with your Pinecone index URL
- **Pinecone API Key**: Loaded from environment variables

## API Endpoints

### Health Check

```http
GET /
```

**Response:**
```json
{
  "message": "ALIVE"
}
```

### Search Query

```http
POST /search-query
```

**Parameters:**
- `search_query` (string): The text query to search for

**Response:**
```json
{
  "urls": {
    "matches": [
      {
        "id": "...",
        "score": 0.95,
        "metadata": {...}
      }
    ]
  }
}
```

## Usage

1. Start the server:
```bash
uvicorn main:app --reload
```

2. The API will be available at `http://localhost:8000`

3. Access the interactive API documentation at `http://localhost:8000/docs`

4. Make a search query:
```bash
curl -X POST "http://localhost:8000/search-query?search_query=your+search+text"
```

## How It Works

1. **Text Embedding**: The search query is processed using CLIP's text encoder to generate a 512-dimensional embedding vector
2. **Normalization**: The embedding is L2-normalized for cosine similarity search
3. **Vector Search**: The normalized embedding is queried against the Pinecone index
4. **Results**: Top 5 most similar vectors (URLs) are returned with their metadata

## Functions

### `get_text_embedding(search_phrase)`
Converts text into a normalized CLIP embedding vector.

### `get_topk_records(q_emb)`
Queries Pinecone index and returns top 5 matching records.

## Environment Variables

| Variable | Description |
|----------|-------------|
| `PINECONE_API_KEY` | Your Pinecone API key |


## Troubleshooting

**Connection Error**: Verify your Pinecone API key and index host URL
**Slow Performance**: Consider using GPU acceleration for embedding generation

## License
- MIT

