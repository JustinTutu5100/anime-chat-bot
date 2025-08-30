from sqlalchemy.orm import Session
from models.character import Character

class CharacterRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self):
        return self.session.query(Character).all()

    def get_by_id(self, char_id: int):
        return self.session.query(Character).filter_by(id=char_id).first()

    def get_by_name(self, name: str):
        return self.session.query(Character).filter_by(name=name).first()

    def get_by_anime_id(self, anime_id: int):
        return self.session.query(Character).filter_by(anime_id=anime_id).all()

    def add(self, character: Character):
        self.session.add(character)
        self.session.commit()
        return character
