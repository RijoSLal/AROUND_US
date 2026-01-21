from fastapi import FastAPI,status
from fastapi.responses import JSONResponse
from transformers import pipeline
from contextlib import asynccontextmanager
from pydantic import BaseModel
from typing import Union, List
import os 
from dotenv import load_dotenv

load_dotenv()

#TODO 
# create a cluster based model with better text-classification embedding, multilanguage if possible
# should be able to handle multiple request at same time utilizing full cores
# add hash based encryption and redis cache for continous request responses

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.pipe = pipeline("text-classification", model="tabularisai/multilingual-sentiment-analysis")
    app.state.key = os.getenv("KEY")
    app.state.max = os.getenv("MAX")
    yield 

app = FastAPI(title="around_us", lifespan=lifespan)

class Item(BaseModel):
    sentence: Union[str, List[str]]
    api_key: str
    

@app.post("/")
async def sentiment(item: Item):
    try:
        if app.state.key == item.api_key:
            type_of = isinstance(item.sentence, list)
            
            if type_of and len(item.sentence) > app.state.max:
                content = {
                    "successful": False,
                }
                return JSONResponse(content=content, status_code=status.HTTP_429_TOO_MANY_REQUESTS)
            
            sentiment = app.state.pipe(item.sentence)
            content = {
                "sentiment": sentiment,
                "batch": type_of,
                "successful": True,
            }
            return JSONResponse(content=content, status_code=status.HTTP_200_OK)
        
        return JSONResponse(content={"successful": False}, status_code=status.HTTP_401_UNAUTHORIZED)
    except Exception:

        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "successful": False,
            }
        )

        # hai