from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.crud import approve_by_auth1, approve_by_auth2, reject_entry

router = APIRouter()


@router.post("/approvals/auth1/approve/{entry_id}")
def auth1_approve(entry_id: int, request: Request, db: Session = Depends(get_db)):
    user = request.session.get("user")
    if not user or user.get("role") != "AUTH1":
        return RedirectResponse("/", status_code=303)
    approve_by_auth1(db, entry_id=entry_id, auth1_id=user["id"])
    return RedirectResponse("/auth1", status_code=303)


@router.post("/approvals/auth1/reject/{entry_id}")
def auth1_reject(entry_id: int, request: Request, remark: str = Form(...), db: Session = Depends(get_db)):
    user = request.session.get("user")
    if not user or user.get("role") != "AUTH1":
        return RedirectResponse("/", status_code=303)
    reject_entry(db, entry_id=entry_id, user_id=user["id"], remark=remark)
    return RedirectResponse("/auth1", status_code=303)


@router.post("/approvals/auth2/approve/{entry_id}")
def auth2_approve(entry_id: int, request: Request, db: Session = Depends(get_db)):
    user = request.session.get("user")
    if not user or user.get("role") != "UNIT_HEAD":
        return RedirectResponse("/", status_code=303)
    approve_by_auth2(db, entry_id=entry_id, auth2_id=user["id"])
    return RedirectResponse("/auth2", status_code=303)


@router.post("/approvals/auth2/reject/{entry_id}")
def auth2_reject(entry_id: int, request: Request, remark: str = Form(...), db: Session = Depends(get_db)):
    user = request.session.get("user")
    if not user or user.get("role") != "UNIT_HEAD":
        return RedirectResponse("/", status_code=303)
    reject_entry(db, entry_id=entry_id, user_id=user["id"], remark=remark)
    return RedirectResponse("/auth2", status_code=303)