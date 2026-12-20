from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from ..database import Base


class ReviewLog(Base):
    __tablename__="review_logs"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    card_id:Mapped[int]=mapped_column(Integer,ForeignKey("flashcards.id",ondelete="CASCADE"),index=True)
    rating:Mapped[int]=mapped_column(Integer)
    user_answer:Mapped[str]=mapped_column(String,default="")
    probability:Mapped[float]=mapped_column(Float,default=0.0)
    score:Mapped[int]=mapped_column(Integer,nullable=True)
    reviewed_at:Mapped[object]=mapped_column(DateTime(timezone=True),server_default=func.now(),index=True)
