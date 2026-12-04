from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from app.auth.router import router as auth_router
from app.pets.router import router as pets_router
from app.documents.router import router as documents_router
from app.admin.router import router as admin_router
from app.auth.router import limiter


app = FastAPI(title="PetDocs", version="1.0")

app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(auth_router)
app.include_router(pets_router)
app.include_router(documents_router)
app.include_router(admin_router)


@app.get("/")
def home():
    return {"message": "Welcome to PetDocs"}