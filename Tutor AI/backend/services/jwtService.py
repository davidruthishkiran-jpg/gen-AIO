from core.config import settings
from datetime import datetime,timedelta,timezone
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer
security=HTTPBearer()
def generateToken(userid,role):
    payload={
        "userid":userid,
        "role":role,
        "iat":datetime.now(timezone.utc),
        "exp":datetime.now(timezone.utc)+timedelta(minutes=1440)}
    return jwt.encode(payload,settings.jwt_secretekey,algorithm="HS256")
def validateToken(sec: dict= Depends(security)):
    token=sec.credentials
    try:
        return jwt.decode(token,settings.jwt_secretekey,algorithms=["HS256"])
    except jwt.InvalidTokenError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired authentication token"
        ) from exc
