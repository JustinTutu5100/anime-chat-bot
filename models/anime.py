
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from models.Base import Base

class Anime(Base):
    __tablename__ = "animes"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False, unique=True)
    genre = Column(String)
    description = Column(String, nullable=True)

    characters = relationship("Character", back_populates="anime", cascade="all, delete-orphan")  

    def __repr__(self):
        return f"<Anime(title='{self.title}', genre='{self.genre}', description='{self.description}')>"
