from fastapi import APIRouter, Depends,Request
from models.aiModel import AIModel
import services.geminiaiService as geminiai
from services.jwtService import validateToken
from fastapi.responses import StreamingResponse
router=APIRouter(prefix="/gemini", tags=["Gemini AI Model"])

@router.post("/ai")
async def ai(data: AIModel,request:Request,payload:dict=Depends(validateToken)):
    return await geminiai.generateResponse(data,request.app.state.db,payload)

@router.post("/stream/ai")
async def streamai(data: AIModel,request:Request,payload:dict=Depends(validateToken)):
    return StreamingResponse(geminiai.generateStreamingResponse(data,request.app.state.db,payload), media_type="text/plain")
@router.post("/tokenization")
async def tokenization(data:AIModel,payload:dict=Depends(validateToken)):
    return await geminiai.analyzeTokenization(data)
@router.get("/tokeneconomics")
async def tokenEconomics(request: Request, payload:dict=Depends(validateToken)):
    return await geminiai.getTokenEconomics(request.app.state.db, payload)