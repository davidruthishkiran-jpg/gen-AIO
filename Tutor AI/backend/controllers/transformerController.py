from fastapi import APIRouter, Depends
from models.transformerModel import TransformerModel
from services.jwtService import validateToken
import services.transformerService as transformer

router = APIRouter(prefix="/transformer", tags=["Transformers"])

@router.post("/bertencoder")
async def bertEncoder(data: TransformerModel, payload: dict=Depends(validateToken)):
    return await transformer.analyzeBERTEncoder(data)
@router.post("/t5")
async def t5(data: TransformerModel, payload: dict=Depends(validateToken)):
    return await transformer.analyzeT5(data)