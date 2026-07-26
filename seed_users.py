from datetime import datetime

from sqlalchemy.orm import Session
from passlib.context import CryptContext

from app.database import SessionLocal
from app.models import User, AnnualBudget

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def seed():
    db: Session = SessionLocal()

    users = [
    {
        "full_name": "Initiator User",
        "email": "akashkanwar@test.com",
        "password": "Admin@123",
        "role": "INITIATOR",
    },
    {
        "full_name": "Authority One",
        "email": "anshikasing@test.com",
        "password": "Admin@123",
        "role": "AUTH1",
    },
    {
        "full_name": "Unit Head",
        "email": "unithead@test.com",
        "password": "Admin@123",
        "role": "UNIT_HEAD",
    },
]

    for u in users:
        existing = db.query(User).filter(User.email == u["email"]).first()

        if existing:
            print(f"✓ {u['email']} already exists")
            continue

        user = User(
            full_name=u["full_name"],
            email=u["email"],
            password_hash=pwd_context.hash(u["password"]),
            role=u["role"],
            is_active=True,
            created_at=datetime.utcnow(),
        )

        db.add(user)

    db.commit()

    budget = db.query(AnnualBudget).filter(
        AnnualBudget.fiscal_year == "2026-27"
    ).first()

    if not budget:
        admin = db.query(User).filter(User.role == "UNIT_HEAD").first()

        budget = AnnualBudget(
            fiscal_year="2026-27",
            allocated_amount=8500000.00,
            set_by=admin.id if admin else None,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )

        db.add(budget)
        db.commit()
        print("✓ Annual budget created")
    else:
        print("✓ Annual budget already exists")

    db.close()


if __name__ == "__main__":
    seed()