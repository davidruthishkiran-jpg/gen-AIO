from fastapi import APIRouter, Depends
from models.decodingModel import DecodingModel
import services.decodingService as decoding
from services.jwtService import validateToken

router = APIRouter(prefix="/decoding", tags=["Decoding Strategy"])

@router.post("/analyze")
async def analyze(data: DecodingModel, payload: dict=Depends(validateToken)):
    return await decoding.analyzeDecoding(data)