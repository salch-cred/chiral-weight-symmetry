from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from src.model import ChiralLayer
app = FastAPI()
layer = ChiralLayer()
class InputData(BaseModel):
    x: List[float]
@app.post("/forward")
def forward(data: InputData):
    import numpy as np
    return {"output": layer.forward(np.array(data.x)).tolist()}