from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer ,OAuth2PasswordRequestForm
from jose import JWTError,jwt
from datetime import datetime,timedelta,timezone
from typing import Optional
from fastapi import Depends , HTTPException , APIRouter
from schemas import RegisterInput


router = APIRouter()

fake_users = []

SECRET_KEY = "my_secret_key"
ALGORITHM = "HS256"
ACCESS_TOKEN_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"] , deprecated ="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login") 


def get_password_hash(password : str):
    return pwd_context.hash(password)

def verify_password(plain_password,hashed_password):
    return pwd_context.verify(plain_password,hashed_password)

# Create a JWT access token with an expiration time
def create_access_token(data:dict , expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=ACCESS_TOKEN_MINUTES))
    to_encode.update({"exp":expire})
    encode_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encode_jwt



async def get_current_user(token:str = Depends(oauth2_scheme)):
    
    try:
        payload = jwt.decode(token , SECRET_KEY ,algorithms=[ALGORITHM] )
        
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return {"username": username}
    
    except JWTError:
        raise HTTPException(status_code=401 , detail="Invalid token")
    
@router.post("/register")

def register(user :RegisterInput):
    
    for u in fake_users:
        if u["username"] == user.username:
            raise HTTPException(status_code=400 , detail="username already exists")
        
        
    hashed_password = get_password_hash(user.password)
    new_user = {"username":user.username , "password":hashed_password}
    fake_users.append(new_user)
    
    return{"detail":"User created successfully"}


@router.post("/login")

async def login(form_data : OAuth2PasswordRequestForm = Depends()):
    user = None
    for u in fake_users:
        if u["username"] == form_data.username:
            user = u
            break
    if not user:
        raise HTTPException(status_code=400, detail="incorrect username or password")
    
    if not verify_password(form_data.password, user["password"]):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    access_token = create_access_token(data={"sub": user["username"]})
    return {"access_token": access_token, "token_type": "bearer"}