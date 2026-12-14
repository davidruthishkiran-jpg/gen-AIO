from fastapi import APIRouter, Depends, Request
from models.embeddingModel import VectorModel, VectorStoreModel, VectorSearchModel
import services.embeddingService as vector
from services.jwtService import validateToken

router = APIRouter(prefix="/embedding", tags=["Embedding"])

@router.post("/similarity")
async def similarity(data: VectorModel, payload: dict=Depends(validateToken)):
    return await vector.analyzeSimilarity(data)

@router.post("/savevector")
async def saveVector(data: VectorStoreModel, request: Request, payload: dict=Depends(validateToken)):
    return await vector.storeVector(data, request.app.state.db)

@router.post("/densesearch")
async def denseSearch(data: VectorSearchModel, request: Request, payload: dict=Depends(validateToken)):
    return await vector.denseSearch(data, request.app.state.db)
@router.post("/tfidfsearch")
async def tfidfSearch(data: VectorSearchModel, request: Request, payload: dict=Depends(validateToken)):
    return await vector.tfidfSearch(data, request.app.state.db)
@router.post("/bm25search")
async def bm25Search(data: VectorSearchModel, request: Request, payload: dict=Depends(validateToken)):
    return await vector.searchBM25(data, request.app.state.db)