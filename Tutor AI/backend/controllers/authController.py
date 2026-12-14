from fastapi import APIRouter,Request,Depends
from models.authModel import SignupModel,LoginModel
#from services.authService import signup as signup_service
import services.authService as auth
from services.jwtService import validateToken

router=APIRouter(prefix="/auth", tags=["Authentication"])
@router.post("/signup")
async def signup(data:SignupModel,request:Request):
    #return signup_service(data)
    return await auth.signup(data,request.app.state.db)
@router.post("/login")
async def login(data:LoginModel,request:Request):
    return await auth.login(data,request.app.state.db)
@router.get("/rbac")
async def rbac(request:Request,payload:dict=Depends(validateToken) ):
    return await auth.rbac(payload,request.app.state.db)
