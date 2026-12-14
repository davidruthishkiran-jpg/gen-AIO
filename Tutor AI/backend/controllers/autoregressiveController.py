from fastapi import APIRouter,Depends
from models.autoregressiveModel import AutoregressiveModel
import services.autoregressiveService as autoregressive
from services.jwtService import validateToken
router=APIRouter(prefix="/autoregressive",tags=["Autoregressive"])
@router.post("/predict")
async def predict(data:AutoregressiveModel,payload:dict=Depends(validateToken)):
    return await autoregressive.analyzeAutoregressive(data)
@router.post("/generateQKV")
async def generateQKV(data:AutoregressiveModel,payload:dict=Depends(validateToken)):
    return await autoregressive.analyzeSelfAttention(data)