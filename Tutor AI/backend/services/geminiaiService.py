from google import genai
from core.config import settings
from datetime import datetime,timezone

import asyncio
from transformers import AutoTokenizer
from functools import lru_cache

client=genai.Client(api_key=settings.gemini_apikey)

async def generateResponse(data,db,payload):
    try:
        prompt=f"""
                    Answer the following question in {data.language}

                    Question:
                    {data.query}
                """

        response=await client.aio.models.generate_content(
            model=settings.gemini_model,
            contents=prompt
        )
        usage=response.usage_metadata
        inputTokens=getattr(usage, "prompt_token_count", 0) or 0
        outputTokens=getattr(usage, "candidates_token_count", 0) or 0
        totalTokens=getattr(usage, "total_token_count", inputTokens + outputTokens) or (inputTokens + outputTokens)
        tokenEconomics=await calculateTokenEconomics(inputTokens, outputTokens, totalTokens)
        analyzeToken=await analyzeTokenization(data)

        economicsData={
            "userid":payload["userid"],
            "model":settings.gemini_model,
            "query":data.query,
            "language":data.language,
            "tokeneconomics":tokenEconomics,
            "analyzeToken":analyzeToken,
            "createdat":datetime.now(timezone.utc)
        }
        tokeneconomics_collection=db["tokeneconomics"]
        #Delete existing history from DB
        await tokeneconomics_collection.delete_one({"userid":payload["userid"]})
        #Insert into DB
        await tokeneconomics_collection.insert_one(economicsData)

        return {"status": True, "response": response.text}
    
    except Exception as e:
        return {"status": False, "message": str(e)}

async def generateStreamingResponse(data,db,payload):
    try:
        prompt=f"""
                    Answer the following question in {data.language}
        
                    Question:
                    {data.query}
                """
        fullresponse=" "

        async for chunk in await client.aio.models.generate_content_stream(
            model=settings.gemini_model,
            contents=prompt
        ):
            if chunk.text:
                fullresponse+=chunk.text
                yield chunk.text
        inputResult=await client.aio.models.count_tokens(
            model=settings.gemini_model,
            contents=prompt
        )
        outputResult=await client.aio.models.count_tokens(
            model=settings.gemini_model,
            contents=fullresponse
        )
        totalTokens=inputResult.total_tokens+outputResult.total_tokens;
        tokenEconomics=await calculateTokenEconomics(
            inputResult.total_tokens,
            outputResult.total_tokens,
            totalTokens
        )
        analyzeToken=await analyzeTokenization(data)
        
        #delete existing history
        economicsData={
            "userid":payload["userid"],
            "model":settings.gemini_model,
            "query":data.query,
            "language":data.language,
            "tokeneconomics":tokenEconomics,
            "analyzeToken":analyzeToken,
            "createdat":datetime.now(timezone.utc)
        }
        tokeneconomics_collection=db["tokeneconomics"]
        #Delete existing history from DB
        await tokeneconomics_collection.delete_one({"userid":payload["userid"]})
        #Insert into DB
        await tokeneconomics_collection.insert_one(economicsData)

    except Exception as e:
        yield f"\n[Error]:{str(e)}"


@lru_cache(maxsize=3)
def loadTokenizer(modelName):
    return AutoTokenizer.from_pretrained(modelName)

def tokenizeText(text, modelName):
    tokenizer = loadTokenizer(modelName)
    encoded = tokenizer(text, add_special_tokens=False)
    tokens = tokenizer.convert_ids_to_tokens(encoded["input_ids"])
    return{
        "tokenizer": modelName,
        "tokens": tokens,
        "token_ids": encoded["input_ids"],
        "token_count": len(encoded["input_ids"])
    }

async def analyzeTokenization(data):
    try:
        tokenizers = {
            "BPE": "gpt2",
            "WordPiece": "bert-base-multilingual-cased",
            "SentencePiece": "google/mt5-small"
        }

        results = {}

        for algorithm, modelName in tokenizers.items():
            results[algorithm] = await asyncio.to_thread(tokenizeText, data.query, modelName)

        return{
            "status": True,
            "language": data.language,
            "query_text": data.query,
            "results": results
        }
    
    except Exception as e:
        return {"status": False, "message": str(e)}
async def calculateTokenEconomics(inputToken,outputToken,totalToken):
    inputCost=(inputToken*settings.input_price_per_million)/1000000
    outputCost=(outputToken*settings.output_price_per_million)/1000000
    totalCost=inputCost+outputCost

    contextWindow=settings.context_window
    contextUtilization=((totalToken /contextWindow)*100 if contextWindow>0 else None)
    return {
        "usage":{
            "input_tokens":inputToken,
            "output_tokens":outputToken,
            "total_tokens":totalToken
        },
        "cost":{
            "input_cost":round(inputCost,8),
            "output_cost":round(outputCost,8),
            "total_cost":round(totalCost,8),
            "currency":"USD",
            "pricing_configured":(settings.input_price_per_million>0 and settings.output_price_per_million>0)

        },
        "context":{
            "context_window":contextWindow,
            "utilization_percentage":round(contextUtilization,2)

        }
    }
async def getTokenEconomics(db, payload):
    try:
        tokeneconomics_collection = db["tokeneconomics"]

        result = await tokeneconomics_collection.find_one(
            {"userid": payload["userid"]},
            {"_id": 0}
        )

        return {"status": True, "data": result}
    except Exception as e:
        return {"status": False, "message": str(e)}