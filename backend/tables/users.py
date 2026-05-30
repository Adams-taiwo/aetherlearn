from sqlalchemy import Column, String, UniqueConstraint
from typing import List

from ..db.session import Base


class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        UniqueConstraint(
            "student_id", "matric_number", "email",
            name="uq_user"
        )
    )

    student_id = Column(String, nullable=False, index=True, primary_key=True, unique=True)
    matric_number = Column(String, nullable=False, primary_key=True, unique=True)
    full_name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    department = Column(String, nullable=False)
    courses = List[Column(String)]
