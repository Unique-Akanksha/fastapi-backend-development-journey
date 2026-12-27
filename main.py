from fastapi import FastAPI
from pydantic import BaseModel

users =[]
next_id=1

class User(BaseModel):
    name:str
    email:str


app = FastAPI()

@app.get('/')
def home():
    return {
        "message":"Welcome to fast API learning.."
    }

@app.get('/users')
def get_users():
    return{
        "message":"User Fetched Successfully",
        "users":users
    }

@app.post('/users')
def create_user(user:User):
    global next_id

    new_user={
        "id":next_id,
        "name":user.name,
        "email":user.email
    }
    users.append(new_user)
    next_id+=1
    return{
        "message":"User Created  Successfully",
        "users":new_user
    }



@app.get('/users/{user_id}')
def get_user_details(user_id:int):
    for user in users:
        print(user)
        if(user["id"]==user_id):
            return user
    return {
        "message":"User Not Found"
    }

@app.delete('/users/{user_id}')
def delete_user(user_id:int):
    for user in users:
        if(user["id"]==user_id):
            index = users.index(user)
            users.pop(index)
            # users.remove(user)
            return {
                "message":"User Deleted Successfull"
            }
    return{
        "message":"User not found"
    }

@app.put('/users/{user_id}')
def update_user(user_id:int,user_data:User):
    for user in users:
        if(user["id"]==user_id):
            user["name"] =user_data.name
            user["email"] =user_data.email
            return{
                    "message":"User Update Successfully",
                    "user":user
                }
                
    return{
        "message":"User not found"
    }




