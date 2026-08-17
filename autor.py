from typing import List
from sqlalchemy import String, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base
from datetime import date

class Autor(Base):
    __tablename__= "autores"

    id: Mapped[int] = mapped_column(
    )
    primary_key=True
    index=True
    nome: Mapped[str] = mapped_column(
         String(100),
        nullable=False
    )
    data_nascimento: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )
    cpf: Mapped[str] = mapped_column(
       String(11),
       nullable=False
    )
    email: Mapped[str] = mapped_column