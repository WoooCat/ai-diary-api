from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from src.services.user_service import UserService
from src.dependencies.service_dependencies import get_user_service
from src.auth.oauth2 import create_access_token
from src.security.hashing import Hash


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login")
async def login(
    request: OAuth2PasswordRequestForm = Depends(),
    user_service: UserService = Depends(get_user_service),
):
    user = await user_service.get_user_by_username(request.username)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Invalid credentials (user not found)"
        )
    if not Hash.verify(user.password, request.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Wrong password"
        )

    access_token = create_access_token(data={"username": user.username})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.id,
        "user_name": user.username
    }
