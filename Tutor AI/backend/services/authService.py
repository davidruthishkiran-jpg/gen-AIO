from datetime import datetime,timezone
from .jwtService import generateToken
from bson import ObjectId
async def signup(data,db):
    email=data.email.strip().lower()
    users_collection=db["users"]
    try:
        user=await users_collection.find_one({"email":email})
        if user:
           raise Exception("User with this email already exists")
        userData={
            "firstname":data.firstname,
            "lastname":data.lastname,
            "email":email,
            "phone":data.phone,
            "password":data.password,
            "role":"USER",
            "isactive":True,
            "createdat":datetime.now(timezone.utc),
            "updatedat":None
        }   
        await users_collection.insert_one(userData)#Insert into DB
        return {
            "status": True,
            "message": "User signed up successfully",
        }
    except Exception as e:
        return {
            "status": False,
            "message": str(e)
        }
async def login(data,db):
    email=data.email.strip().lower()
    password=data.password.strip()
    users_collection=db["users"]
    menus_collection=db["menus"]

    try:
        user=await users_collection.find_one({
            "email":email,
            "password":password,
            "isactive":True})
        if not user:
            raise Exception("Invalid user or credentials")
        token=generateToken(str(user["_id"]),user["role"])
        userData={"firstname":user["firstname"],"lastname":user["lastname"]}
        menus=await menus_collection.find(
            {"roles": user["role"]},
             {"_id":0,"menu":1,"path":1,"icon":1,"displayorder":1}).sort("displayorder",1).to_list(length=None)
        return {
            "status": True,
            "message": "Login successful",
            "user": userData,
            "token": token,
            "menus": menus
        }
        if user["password"]!=password:
            raise Exception("Invalid password")
    except Exception as e:
        return {
            "status": False,
            "message": str(e)
        }
    return {
        "status": True,
        "message": "User signed in successfully",
        "data":data.model_dump()
    }
async def rbac(payload,db):
    users_collection=db["users"]
    menus_collection=db["menus"]
    try:
        userid=payload["userid"]
        role=payload["role"]
        user=await users_collection.find_one({"_id":ObjectId(userid)},{"_id":0,"firstname":1,"lastname":1})
        menus=await menus_collection.find(
            {"roles": role},
             {"_id":0,"menu":1,"path":1,"icon":1,"displayorder":1}).sort("displayorder",1).to_list(length=None)
        return{"status": True,"user":user,"menus":menus}
    except Exception as e:
        return {"status": False,"message": str(e)}