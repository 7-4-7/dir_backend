from config import model, processor, pc, INDEX_HOST
import torch

def get_text_embedding(search_phrase):
        inputs = processor(
        text=search_phrase,
        return_tensors="pt",
        padding=True
    )

        with torch.no_grad():
            text_embeds = model.get_text_features(**inputs)

        text_embeds = text_embeds / text_embeds.norm(p=2, dim=-1, keepdim=True)

        return text_embeds.cpu().numpy().tolist()

def get_topk_records(q_emb):
    index = pc.Index(host=INDEX_HOST)
    matches = index.query(
                    namespace="__default__",
                    vector=q_emb, 
                    top_k=5,
                    include_metadata=True,
                    include_values=False
                )
    return matches.to_dict()

    