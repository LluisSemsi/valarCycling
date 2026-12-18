from sqlalchemy import DateTime, Identity, String, func, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Usuario(Base):
    __tablename__ = "usuarios"

    # columnas
    id: Mapped[int] = mapped_column(Identity(), primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True)
    nombre: Mapped[str] = mapped_column(String(100))
    password_hash: Mapped[str] = mapped_column(String(255))
    activo: Mapped[bool] = mapped_column(server_default=text("true"))
    creado_en: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    # __repr__...
    def __repr__(self) -> str:
        return f"Usuario: [id: {self.id!r}, email: {self.email!r}, nombre: {self.nombre!r}, activo: {self.activo!r}, creado_en: {self.creado_en!r}]"
