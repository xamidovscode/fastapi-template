from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import mapped_column, Mapped, relationship
from app.db.base import Base


class AboutUs1(Base):
    __tablename__ = 'about_us1'

    title: Mapped[str] = mapped_column(String(255), nullable=True)
    desc: Mapped[str] = mapped_column(String(255), nullable=True)
    image_path: Mapped[str] = mapped_column(String(255), nullable=True)
    tenant_id: Mapped[str] = mapped_column(String(255), nullable=False)

    extra_data: Mapped[list['AboutUs1ExtraData']] = relationship(
        back_populates='about_us1', cascade="all, delete-orphan"
    )


class AboutUs1ExtraData(Base):
    __tablename__ = 'about_us1_extra_data'

    about_us1_id: Mapped[int] = mapped_column(ForeignKey('about_us1.id'))
    name: Mapped[str] = mapped_column(String(255), nullable=True)
    tenant_id: Mapped[str] = mapped_column(String(255), nullable=False)
    order: Mapped[int] = mapped_column(default=0)

    about_us1: Mapped["AboutUs1"] = relationship(back_populates="extra_data")


class WeInNumbers(Base):
    __tablename__ = 'we_in_numbers'

    icon: Mapped[str] = mapped_column(String(255), nullable=False)
    key: Mapped[str] = mapped_column(String(255), nullable=False)
    value: Mapped[str] = mapped_column(String(255), nullable=False)
    order: Mapped[int] = mapped_column(default=0)