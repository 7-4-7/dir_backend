from fastapi import FastAPI

from utils import get_text_embedding, get_topk_records

app = FastAPI()

@app.get('/')
def health_check():
    return {'message' : "ALIVE"}

@app.post('/searh-query')
def search_query(search_query : str):
    embedding = get_text_embedding(search_query)
    retrieved_urls = get_topk_records(embedding)
    return {"urls" : retrieved_urls}
    
    