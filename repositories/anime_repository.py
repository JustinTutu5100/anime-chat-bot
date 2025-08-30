from sqlalchemy.orm import Session
from models.anime import Anime
from services.database import SessionLocal  

class AnimeRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self):
        return self.session.query(Anime).all()

    def get_by_id(self, anime_id: int):
        return self.session.query(Anime).filter_by(id=anime_id).first()

    def get_by_title(self, title: str):
       
        return self.session.query(Anime).filter(Anime.title.ilike(f"%{title}%")).first()

    def add(self, anime: Anime):
        self.session.add(anime)
        self.session.commit()
        return anime

    def update_description(self, anime_id: int, description: str):
        anime = self.get_by_id(anime_id)
        if anime:
            anime.description = description
            self.session.commit()
        return anime

    
    def get_anime_info(self, title: str):
        anime = self.session.query(Anime).filter(Anime.title.ilike(f"%{title}%")).first()

        if not anime:
            return f"Sorry, I don’t know about {title}."

        return anime.description or "No description available."
