from database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Data, ForeignKey
from datatime import date
from typing import 



class Livro(Base):
    ___tablename___ = "Livros"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True

    )

    titulo: Mapped[str] = mapped_column(
        String(100),
        nullable=False

    )

    data_lancamento: Mapped[date] = mapped_column(
        Date,
        nullable=False

    )
    paginas: Mapped[int] = mapped_column(
        nullable=False

    )
    genero: Mapped[str] = mapped_column(
        String(30),
        nullable=False

    )
    autor_id: Mapped[int]= mapped_column(
        ForeignKey("autores.id")
        nullable=False
    )
      
    autor: Mapped["Autor"] = relationship(
        back_populates="Livros"
    )
