from datetime import datetime
from sqlalchemy.orm import Session
from passlib.context import CryptContext

from app.models import User, Entry, AnnualBudget, AuditLog

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# -------------------------
# User Operations
# -------------------------

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def get_user_by_id(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


def authenticate_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    if not user:
        return None

    if not pwd_context.verify(password, user.password_hash):
        return None

    if not user.is_active:
        return None

    return user


# -------------------------
# Entry Operations
# -------------------------

def create_entry(
    db: Session,
    pr_no: str,
    entry_date,
    cost,
    budget,
    remarks,
    initiator_id: int,
):
    entry = Entry(
        pr_no=pr_no,
        entry_date=entry_date,
        cost=cost,
        budget=budget,
        remarks=remarks,
        initiator_id=initiator_id,
        initiator_signed_at=datetime.utcnow(),
        status="PENDING_AUTH1",
    )

    db.add(entry)
    db.commit()
    db.refresh(entry)

    add_audit_log(
        db,
        entry.id,
        initiator_id,
        "CREATE",
        "Entry created and submitted to AUTH1",
    )

    return entry


def get_entry(db: Session, entry_id: int):
    return db.query(Entry).filter(Entry.id == entry_id).first()


def get_all_entries(db: Session):
    return db.query(Entry).order_by(Entry.created_at.desc()).all()


def get_entries_by_initiator(db: Session, initiator_id: int):
    return (
        db.query(Entry)
        .filter(Entry.initiator_id == initiator_id)
        .order_by(Entry.created_at.desc())
        .all()
    )


def get_pending_auth1(db: Session):
    return db.query(Entry).filter(
        Entry.status == "PENDING_AUTH1"
    ).all()


def get_pending_auth2(db: Session):
    return db.query(Entry).filter(
        Entry.status == "PENDING_AUTH2"
    ).all()


# -------------------------
# Approval Workflow
# -------------------------

def approve_by_auth1(db: Session, entry_id: int, auth1_id: int, remark: str = ""):
    entry = get_entry(db, entry_id)

    if not entry:
        return None

    entry.auth1_id = auth1_id
    entry.auth1_signed_at = datetime.utcnow()
    entry.auth1_remark = remark
    entry.status = "PENDING_AUTH2"

    db.commit()
    db.refresh(entry)

    add_audit_log(
        db,
        entry.id,
        auth1_id,
        "AUTH1_APPROVED",
        remark,
    )

    return entry


def approve_by_auth2(db: Session, entry_id: int, auth2_id: int, remark: str = ""):
    entry = get_entry(db, entry_id)

    if not entry:
        return None

    entry.auth2_id = auth2_id
    entry.auth2_signed_at = datetime.utcnow()
    entry.auth2_remark = remark
    entry.status = "COMPLETED"

    db.commit()
    db.refresh(entry)

    add_audit_log(
        db,
        entry.id,
        auth2_id,
        "UNIT_HEAD_APPROVED",
        remark,
    )

    return entry


def reject_entry(db: Session, entry_id: int, user_id: int, remark: str):
    entry = get_entry(db, entry_id)

    if not entry:
        return None

    entry.status = "REJECTED"

    db.commit()
    db.refresh(entry)

    add_audit_log(
        db,
        entry.id,
        user_id,
        "REJECTED",
        remark,
    )

    return entry


# -------------------------
# Budget Operations
# -------------------------

def get_current_budget(db: Session):
    return (
        db.query(AnnualBudget)
        .order_by(AnnualBudget.created_at.desc())
        .first()
    )


def update_budget(
    db: Session,
    fiscal_year: str,
    allocated_amount,
    set_by: int,
):
    budget = (
        db.query(AnnualBudget)
        .filter(AnnualBudget.fiscal_year == fiscal_year)
        .first()
    )

    if budget:
        budget.allocated_amount = allocated_amount
        budget.updated_at = datetime.utcnow()
    else:
        budget = AnnualBudget(
            fiscal_year=fiscal_year,
            allocated_amount=allocated_amount,
            set_by=set_by,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        db.add(budget)

    db.commit()
    db.refresh(budget)

    return budget


# -------------------------
# Audit Log
# -------------------------

def add_audit_log(
    db: Session,
    entry_id: int,
    user_id: int,
    action: str,
    details: str = "",
):
    log = AuditLog(
        entry_id=entry_id,
        user_id=user_id,
        action=action,
        details=details,
        created_at=datetime.utcnow(),
    )

    db.add(log)
    db.commit()

    return log
