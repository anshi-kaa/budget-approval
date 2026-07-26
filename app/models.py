from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Date,
    DateTime,
    DECIMAL,
    Enum,
    ForeignKey,
)
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(150), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(
        Enum("INITIATOR", "AUTH1", "UNIT_HEAD", name="user_roles"),
        nullable=False,
    )
    from sqlalchemy import Boolean
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime)


class AnnualBudget(Base):
    __tablename__ = "annual_budget"

    id = Column(Integer, primary_key=True, index=True)
    fiscal_year = Column(String(20), unique=True, nullable=False)
    allocated_amount = Column(DECIMAL(14, 2), nullable=False)

    set_by = Column(Integer, ForeignKey("users.id"))

    created_at = Column(DateTime)
    updated_at = Column(DateTime)

    creator = relationship("User")


class Entry(Base):
    __tablename__ = "entries"

    id = Column(Integer, primary_key=True, index=True)

    pr_no = Column(String(50), nullable=False)
    entry_date = Column(Date, nullable=False)

    cost = Column(DECIMAL(14, 2), nullable=False)
    budget = Column(DECIMAL(14, 2), nullable=False)

    remarks = Column(Text)

    status = Column(
        Enum(
            "DRAFT",
            "PENDING_AUTH1",
            "PENDING_AUTH2",
            "COMPLETED",
            "REJECTED",
            name="entry_status",
        ),
        default="DRAFT",
    )

    initiator_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    initiator_signed_at = Column(DateTime)

    auth1_id = Column(Integer, ForeignKey("users.id"))
    auth1_signed_at = Column(DateTime)
    auth1_remark = Column(Text)

    auth2_id = Column(Integer, ForeignKey("users.id"))
    auth2_signed_at = Column(DateTime)
    auth2_remark = Column(Text)

    created_at = Column(DateTime)
    updated_at = Column(DateTime)

    initiator = relationship("User", foreign_keys=[initiator_id])
    auth1 = relationship("User", foreign_keys=[auth1_id])
    auth2 = relationship("User", foreign_keys=[auth2_id])


class AuditLog(Base):
    __tablename__ = "audit_log"

    id = Column(Integer, primary_key=True, index=True)

    entry_id = Column(Integer, ForeignKey("entries.id"))
    user_id = Column(Integer, ForeignKey("users.id"))

    action = Column(String(50), nullable=False)
    details = Column(Text)

    created_at = Column(DateTime)

    entry = relationship("Entry")
    user = relationship("User")