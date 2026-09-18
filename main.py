from fastapi import FastAPI, HTTPException, Depends
from app.repositories.user_repository import UserRepository
from app.models.users import UserCreate, UserUpdate
from sqlalchemy.orm import Session
from app.database.dependencies import get_db
from app.services.auth_service import hash_password

app = FastAPI()

@app.get("/")
def hello():
    return {"message":"Hello Nexora"}

@app.get("/users")
def get_users(
    name: str | None = None,
    email: str | None = None,
    db:Session=Depends(get_db)
    ):

    if name is not None and email is not None:
        raise HTTPException(
            status_code=400,
            detail="Please Provide either name or email not both"
        )

    user_repository = UserRepository(db)

    if name is None and email is None:
        return user_repository.get_all_users()

    success = user_repository.get_user(
        name = name,
        email = email
    )
    return success

@app.post("/users")
def create_user(user:UserCreate, db:Session = Depends(get_db)):

    user_repository = UserRepository(db)
    password_hash = hash_password(user.password)

    success = user_repository.add_user(
        user.name,
        user.email,
        password_hash
    )

    if not success:
        raise HTTPException(
            status_code = 400,
            detail="Email already exists"
        )

    return {"message": "User Created Succesfully"}

@app.patch("/users/{user_id}")
def update_user(user_id: int, user:UserUpdate, db:Session= Depends(get_db)):
    user_repository= UserRepository(db)
    success = user_repository.update_user(
        user_id,
        name = user.name,
        email = user.email
    )
    if success == "not_found":
        raise HTTPException(
            status_code=404,
            detail="User Not Found"
        )
    if success == "email_exist":
        raise HTTPException(
            status_code = 409,
            detail = "Email Already Exist",
        )
    return {"message": "User Updated Successfully"}

@app.delete("/users/{user_id}")
def delete_user(user_id:int, db:Session= Depends(get_db)):
    user_repository =UserRepository(db)
    success = user_repository.delete_user(
        user_id
    )

    if not success:
        raise HTTPException(
            status_code=404,
            detail="User Not Found"
        )
    return {"message": "User Deleted Successfully"}

