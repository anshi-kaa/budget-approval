from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.crud import authenticate_user

router = APIRouter()


def get_current_user(request: Request):
    user = request.session.get("user")

    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")

    return user


@router.post("/login")
def login(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    user = authenticate_user(db, email, password)

    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    request.session["user"] = {
        "id": user.id,
        "name": user.full_name,
        "email": user.email,
        "role": user.role,
    }

    if user.role == "INITIATOR":
        return RedirectResponse("/initiator", status_code=303)

    if user.role == "AUTH1":
        return RedirectResponse("/auth1", status_code=303)

    if user.role == "UNIT_HEAD":
        return RedirectResponse("/auth2", status_code=303)

    return RedirectResponse("/", status_code=303)


@router.get("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/", status_code=303)


def require_role(role: str):
    def checker(request: Request):
        user = request.session.get("user")

        if not user:
            raise HTTPException(status_code=401, detail="Login required")

        if user["role"] != role:
            raise HTTPException(status_code=403, detail="Access denied")

        return user

    return checker
