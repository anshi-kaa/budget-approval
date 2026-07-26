from fastapi import FastAPI, Request, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from sqlalchemy.orm import Session
from app.database import Base, engine
from app import models

from app.database import get_db
from app.crud import get_current_budget, get_entries_by_initiator, get_all_entries, get_pending_auth1, get_pending_auth2
from app.routers.auth import router as auth_router
from app.routers.entries import router as entries_router
from app.routers.approvals import router as approvals_router


app = FastAPI()

Base.metadata.create_all(bind=engine)

app.add_middleware(
    SessionMiddleware,
    secret_key="this-is-my-secret-key-change-it"
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(auth_router)
app.include_router(entries_router)
app.include_router(approvals_router)

templates = Jinja2Templates(directory="app/templates")


@app.get("/")
async def login(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.get("/initiator")
async def initiator(request: Request, db: Session = Depends(get_db)):
    user = request.session.get("user")
    if not user or user.get("role") != "INITIATOR":
        return RedirectResponse("/", status_code=303)

    budget = get_current_budget(db)
    entries = get_entries_by_initiator(db, initiator_id=user["id"])
    all_entries = get_all_entries(db)

    spent_amount = sum(e.cost for e in all_entries if e.status not in ("REJECTED", "DRAFT"))

    if budget:
        remaining_amount = budget.allocated_amount - spent_amount
        spent_percentage = int((spent_amount / budget.allocated_amount) * 100) if budget.allocated_amount > 0 else 0
    else:
        remaining_amount = 0
        spent_percentage = 0

    error = request.query_params.get("error")

    return templates.TemplateResponse(
        request=request,
        name="initiator.html",
        context={
            "user": user,
            "budget": budget,
            "spent_amount": spent_amount,
            "remaining_amount": remaining_amount,
            "spent_percentage": spent_percentage,
            "entries": entries,
            "error": error
        }
    )


@app.get("/auth1")
async def auth1(request: Request, db: Session = Depends(get_db)):
    user = request.session.get("user")
    if not user or user.get("role") != "AUTH1":
        return RedirectResponse("/", status_code=303)

    budget = get_current_budget(db)
    pending_entries = get_pending_auth1(db)
    all_entries = get_all_entries(db)

    spent_amount = sum(e.cost for e in all_entries if e.status not in ("REJECTED", "DRAFT"))

    if budget:
        remaining_amount = budget.allocated_amount - spent_amount
        spent_percentage = int((spent_amount / budget.allocated_amount) * 100) if budget.allocated_amount > 0 else 0
    else:
        remaining_amount = 0
        spent_percentage = 0

    error = request.query_params.get("error")

    return templates.TemplateResponse(
        request=request,
        name="auth1.html",
        context={
            "user": user,
            "budget": budget,
            "spent_amount": spent_amount,
            "remaining_amount": remaining_amount,
            "spent_percentage": spent_percentage,
            "pending_entries": pending_entries,
            "all_entries": all_entries,
            "error": error
        }
    )


@app.get("/auth2")
async def auth2(request: Request, db: Session = Depends(get_db)):
    user = request.session.get("user")
    if not user or user.get("role") != "UNIT_HEAD":
        return RedirectResponse("/", status_code=303)

    budget = get_current_budget(db)
    pending_entries = get_pending_auth2(db)
    all_entries = get_all_entries(db)

    spent_amount = sum(e.cost for e in all_entries if e.status not in ("REJECTED", "DRAFT"))

    if budget:
        remaining_amount = budget.allocated_amount - spent_amount
        spent_percentage = int((spent_amount / budget.allocated_amount) * 100) if budget.allocated_amount > 0 else 0
    else:
        remaining_amount = 0
        spent_percentage = 0

    error = request.query_params.get("error")

    return templates.TemplateResponse(
        request=request,
        name="auth2.html",
        context={
            "user": user,
            "budget": budget,
            "spent_amount": spent_amount,
            "remaining_amount": remaining_amount,
            "spent_percentage": spent_percentage,
            "pending_entries": pending_entries,
            "all_entries": all_entries,
            "error": error
        }
    )