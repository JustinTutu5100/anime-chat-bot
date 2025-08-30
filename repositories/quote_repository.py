from sqlalchemy.orm import Session
from models.quote import Quote
from models.character import Character

class QuoteRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self):
        return self.session.query(Quote).all()

    def get_by_id(self, quote_id: int):
        return self.session.query(Quote).filter_by(id=quote_id).first()

    def get_by_character_id(self, character_id: int):
        return self.session.query(Quote).filter_by(character_id=character_id).all()

    def get_by_anime_id(self, anime_id: int):
        # join with Character table to filter by anime_id
        return (
            self.session.query(Quote)
            .join(Character)
            .filter(Character.anime_id == anime_id)
            .all()
        )

    def add(self, quote: Quote):
        self.session.add(quote)
        self.session.commit()
        return quote
