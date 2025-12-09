# demo of how to use faker to seed realistic looking data
# pip install faker
from typing import Any
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String
from faker import Faker  # MIT License = Gratis att använda, även i betalprojekt
from database.db import My_Debug_Session, My_Session


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    def __init__(self, **kw: Any):
        super().__init__(**kw)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    full_name: Mapped[str] = mapped_column(String(255))
    city: Mapped[str] = mapped_column(String(255))
    street: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(
        String(255), nullable=True, unique=True, default=None
    )


if __name__ == "__main__":
    # My_Session.begin() # auto-commits

    with My_Session() as session:
        if session.query(User).count() == 0:
            for _ in range(500):
                fake = Faker("sv_SE")
                random_name = fake.name()
                random_city = fake.city()
                random_street = fake.street_address()
                email = fake.unique.email()
                user = User(
                    full_name=random_name,
                    city=random_city,
                    street=random_street,
                    email=email,
                )

                session.add(user)

            session.commit()

# session.close() is automatic in a with statement

# Base.metadata.create_all(engine) Ska inte finnas!!!!
