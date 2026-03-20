import os
from datetime import datetime

from sqlalchemy import DateTime, Float, Integer, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://ml_service_user:ml_service_password@postgres:5432/ml_service_db",
)


class Base(DeclarativeBase):
    pass


class PredictionLog(Base):
    __tablename__ = "prediction_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    feature_1: Mapped[float] = mapped_column(Float, nullable=False)
    feature_2: Mapped[float] = mapped_column(Float, nullable=False)
    prediction: Mapped[float] = mapped_column(Float, nullable=False)
    latency_ms: Mapped[float] = mapped_column(Float, nullable=False)
    model_version: Mapped[str] = mapped_column(String(64), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)


engine = create_engine(DATABASE_URL, pool_pre_ping=True)


def init_db() -> None:
    Base.metadata.create_all(bind=engine)


def save_prediction(
    feature_1: float,
    feature_2: float,
    prediction: float,
    latency_ms: float,
    model_version: str,
) -> None:
    with Session(engine) as session:
        row = PredictionLog(
            feature_1=feature_1,
            feature_2=feature_2,
            prediction=prediction,
            latency_ms=latency_ms,
            model_version=model_version,
        )
        session.add(row)
        session.commit()
