from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from models.Base import Base

class Quote(Base):
    __tablename__ = "quotes"

    id = Column(Integer, primary_key=True)
    text = Column(String, nullable=False)

    character_id = Column(Integer, ForeignKey("characters.id"))
    character = relationship("Character", backref="quotes")

    def __repr__(self):
        return f"<Quote(text='{self.text[:20]}...')>"
