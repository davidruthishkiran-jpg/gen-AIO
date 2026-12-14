from pydantic import BaseModel, Field
class DecodingModel(BaseModel):
    query: str=Field(min_length=1,max_length=2000)
    temperature:float=Field(default=1.0,gt=0,le=2)
    topK:int=Field(default=50,ge=1,le=100)
    topP:float=Field(default=0.9,gt=0,le=1)