from fastapi import APIRouter,Query,Response,Form
from pydantic import BaseModel,Field
from typing import List
router = APIRouter()
data = []
class User(BaseModel):
    name: str
    age: int = Field(le=100)

@router.get("/")
async def get_user_discount(user:str,amount:int,discount:float=Query(ge=0, le=100)):
    return {"discount":f"{user} got a discount of {amount*(discount/100)}"}

@router.post("/",response_model=List[User])
async def post_user_detail(nm: str = Form(...),age:int=Form(...)):
    d = User(name=nm,age=age)
    data.append(d.dict())
    return data
