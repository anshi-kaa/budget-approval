from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db
from app.crud import create_entry

router = APIRouter()


@router.get("/entries")
def get_entries():
    return {"message": "Entries Module"}


@router.post("/entries")
def create_new_entry(
    request: Request,
    pr_no: str = Form(...),
    entry_date: str = Form(...),
    cost: float = Form(...),
    budget: float = Form(...),
    remarks: str = Form(""),
    db: Session = Depends(get_db)
):
    user = request.session.get("user")
    if not user or user.get("role") != "INITIATOR":
        return RedirectResponse("/", status_code=303)

    try:
        parsed_date = datetime.strptime(entry_date, "%Y-%m-%d").date()
        create_entry(
            db=db,
            pr_no=pr_no,
            entry_date=parsed_date,
            cost=cost,
            budget=budget,
            remarks=remarks,
            initiator_id=user["id"]
        )
    except Exception as e:
        return RedirectResponse(f"/initiator?error={str(e)}", status_code=303)

    return RedirectResponse("/initiator", status_code=303)