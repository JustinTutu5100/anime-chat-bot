import json
from services.database import SessionLocal, engine
from models.Base import Base
from models.anime import Anime
from models.character import Character
from models.quote import Quote

def init_db():
    """Create all tables"""
    Base.metadata.create_all(bind=engine)

def seed_data():
    """Load seed data from JSON without duplicates"""
    session = SessionLocal()

    
    with open("data/anime_quotes.json", "r") as f:
        data = json.load(f)

    for a in data.get("animes", []):
        anime = session.query(Anime).filter_by(id=a["id"]).first()
        if anime:
            
            anime.title = a["title"]
            anime.genre = a.get("genre", anime.genre)
            anime.description = a.get("description", anime.description)
        else:
            anime = Anime(
                id=a["id"],
                title=a["title"],
                genre=a.get("genre", ""),
                description=a.get("description", "")
            )
            session.add(anime)

    for q in data.get("quotes", []):
        exists = session.query(Quote).filter_by(id=q["id"]).first()
        if not exists:
            quote = Quote(id=q["id"], text=q["text"], character_id=q["character_id"])
            session.add(quote)

    
    with open("data/characters.json", "r") as f:
        chars = json.load(f)

    for c in chars.get("characters", []):
        exists = session.query(Character).filter_by(id=c["id"]).first()
        if not exists:
            character = Character(
                id=c["id"],
                name=c["name"],
                role=c.get("role", ""),
                anime_id=c["anime_id"]
            )
            session.add(character)

    session.commit()
    session.close()
