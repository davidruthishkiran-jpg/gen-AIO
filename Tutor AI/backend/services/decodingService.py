import torch
import asyncio

from functools import lru_cache
from transformers import GPT2Tokenizer, GPT2LMHeadModel

@lru_cache(maxsize=1)
def loadGPT2Model():
    tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
    model = GPT2LMHeadModel.from_pretrained("gpt2")

    model.eval()
    model.to("cpu")

    return tokenizer, model

def decoding(data):
    tokenizer, model = loadGPT2Model()

    inputs = tokenizer(data.query, return_tensors="pt")
    inputIds = inputs["input_ids"]

    with torch.inference_mode():
        outputs = model.generate(
            inputIds,
            do_sample=True,
            temperature=data.temperature,
            top_k=data.topK,
            top_p=data.topP
            )

    generateText = tokenizer.decode(outputs[0], skip_special_token=True)

    return {
        "status": True,
        "query": data.query,
        "generatedText": generateText,
        "decodingConfiguration": {
            "temperature": data.temperature,
            "topK": data.topK,
            "topP": data.topP
        }
    }

async def analyzeDecoding(data):
    try:
        return await asyncio.to_thread(decoding, data)
    except Exception as e:
        return {"status": False, "message": str(e)}