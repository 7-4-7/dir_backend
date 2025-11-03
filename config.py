from transformers import CLIPModel, CLIPProcessor
import os
from pinecone import Pinecone
from dotenv import load_dotenv

load_dotenv()

model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")


PINECONE_API_KEY = os.getenv('PINECONE_API_KEY')
pc = Pinecone(api_key=PINECONE_API_KEY)
INDEX_HOST = "https://dir-main-index-wvoooip.svc.aped-4627-b74a.pinecone.io"