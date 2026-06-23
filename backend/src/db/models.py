import uuid
from datetime import datetime

import sqlalchemy.dialects.sqlite as sq
from sqlmodel import Column, Field, Relationship, SQLModel


class User(SQLModel, table=True):
    __tablename__ = "users"
    uid: uuid.UUID = Field(
        sa_column=Column(sq.UUID, nullable=False, primary_key=True, default=uuid.uuid4)
    )
    username: str
    email: str
    first_name: str
    last_name: str
    role: str = Field(
        sa_column=Column(sq.VARCHAR, nullable=False, server_default="user")
    )
    is_verified: bool = Field(default=False)
    password_hash: str = Field(
        sa_column=Column(sq.VARCHAR, nullable=False), exclude=True
    )
    created_at: datetime = Field(sa_column=Column(sq.TIMESTAMP, default=datetime.now))
    update_at: datetime = Field(sa_column=Column(sq.TIMESTAMP, default=datetime.now))

    def __repr__(self):
        return f"<User {self.username}>"
