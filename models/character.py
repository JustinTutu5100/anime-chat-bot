
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from models.Base import Base

class Character(Base):
    __tablename__ = "characters"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    role = Column(String)

    anime_id = Column(Integer, ForeignKey("animes.id"))
    anime = relationship("Anime", back_populates="characters")  

    def __repr__(self):
        return f"<Character(name='{self.name}', role='{self.role}')>"
