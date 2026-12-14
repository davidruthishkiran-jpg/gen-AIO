from fastapi import FastAPI
from controllers.init import *
from database.mongodb import lifespan
from core.config import settings
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="TutorAI Application", 
    description="A simple TutorAI application.", 
    version="1.0.0",
    lifespan=lifespan
)

#Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"]
)

# Register all routers here
app.include_router(AuthRouter)
app.include_router(GeminiAIRouter)
app.include_router(AutoregressiveRouter)
app.include_router(TransformerRouter)
app.include_router(DecodingRouter)
app.include_router(EmbeddingRouter)

@app.get("/", tags=["Root"])
async def root():
    return {"message": "Hello World"}