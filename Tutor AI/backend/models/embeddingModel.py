from pydantic import BaseModel,Field

class VectorModel(BaseModel):
    text1: str = Field(min_length=1, max_length=2000)
    text2: str = Field(min_length=1, max_length=2000)

class VectorStoreModel(BaseModel):
    title:str=Field(min_length=1,max_length=200)
    description:str=Field(min_length=1,max_length=2000)
class VectorSearchModel(BaseModel):
    query: str = Field(min_length=1, max_length=2000)
    topk: int = Field(default=2, ge=1, le=10)
