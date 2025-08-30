import random
import re
from repositories.anime_repository import AnimeRepository
from repositories.character_repository import CharacterRepository
from repositories.quote_repository import QuoteRepository
from .database import SessionLocal
from models.character import Character
from models.anime import Anime
from models.quote import Quote
from .image_service import generate_anime_image


class ChatService:
    def __init__(self):
        self.session = SessionLocal()
        self.anime_repo = AnimeRepository(self.session)
        self.char_repo = CharacterRepository(self.session)
        self.quote_repo = QuoteRepository(self.session)

    def generate_response(self, user_input: str) -> str:
        user_input_lower = user_input.lower()

      
        if "image of" in user_input_lower:
            character_name = user_input_lower.replace("image of", "").strip()
            character = self.char_repo.session.query(Character).filter(
                Character.name.ilike(f"%{character_name}%")
            ).first()
            if character and getattr(character, "image_url", None):
                return f"Here’s an image of {character.name}: {character.image_url}"
            return f"Sorry, I don’t have an image for {character_name}."

       
        if "quote" in user_input_lower:
            character_name = user_input_lower.replace("quote", "").strip()
            character = self.char_repo.session.query(Character).filter(
                Character.name.ilike(f"%{character_name}%")
            ).first()
            if character and character.quotes:
                return f"{character.name}: \"{character.quotes[0].text}\""
            return f"Sorry, I don’t have any quotes for {character_name}."

       
        if "tell me about" in user_input_lower:
            anime_title = user_input_lower.replace("tell me about", "").strip()
            anime = self.anime_repo.get_by_title(anime_title)
            if anime:
                return anime.description or f"Sorry, I don’t have a description for {anime_title}."
            else:
                print("Hmm... I don’t know about that yet.")
                teach_input = input("🤖 Do you want to teach me this info for the future? (yes/no) ").strip().lower()
                if teach_input == "yes":
                    anime_title = input("Enter the anime title: ").strip()
                    anime_description = input("Enter a description for the anime (optional): ").strip()
                    character_name = input("Enter the character name (optional): ").strip()
                    quote_text = input("Enter a quote for this character (optional): ").strip()

                  
                    anime = self.anime_repo.get_by_title(anime_title)
                    if not anime:
                        anime = Anime(title=anime_title, description=anime_description or None)
                        self.anime_repo.add(anime)
                    elif anime_description:
                        anime.description = anime_description
                        self.anime_repo.session.commit()

                    
                    if character_name:
                        character = self.char_repo.session.query(Character).filter_by(name=character_name).first()
                        if not character:
                            character = Character(name=character_name, anime_id=anime.id)
                            self.char_repo.add(character)

                        
                        if quote_text:
                            quote = self.quote_repo.session.query(Quote).filter_by(
                                text=quote_text, character_id=character.id
                            ).first()
                            if not quote:
                                quote = Quote(text=quote_text, character_id=character.id)
                                self.quote_repo.add(quote)

                    return f" Thanks! I’ve learned about {anime_title}."
                return "Okay, I won’t save it then."

       
        if "which anime is" in user_input_lower and "from" in user_input_lower:
            match = re.search(r"which anime is (.+) from", user_input_lower)
            if match:
                character_name = match.group(1).strip()
                character = self.char_repo.session.query(Character).filter(
                    Character.name.ilike(f"%{character_name}%")
                ).first()
                if character and character.anime:
                    return f"{character.name} is from the anime {character.anime.title}."
                else:
                    print(f"🤖 I don’t know which anime {character_name} is from.")
                    teach_input = input("Do you want to teach me? (yes/no) ").strip().lower()
                    if teach_input == "yes":
                        anime_title = input("Enter the anime title: ").strip()
                        anime_description = input("Enter a description for the anime (optional): ").strip()

                       
                        anime = self.anime_repo.get_by_title(anime_title)
                        if not anime:
                            anime = Anime(title=anime_title, description=anime_description or None)
                            self.anime_repo.add(anime)

                        
                        character = Character(name=character_name, anime_id=anime.id)
                        self.char_repo.add(character)
                        return f"Thanks! I’ve learned that {character_name} is from {anime_title}."
                    return f"Okay, I won’t save it then."

       
        character = self.char_repo.session.query(Character).filter(
            Character.name.ilike(f"%{user_input_lower}%")
        ).first()
        if character:
            quotes_text = "\n - ".join([q.text for q in character.quotes]) if character.quotes else "No quotes available."
            return f"Character: {character.name}\n - {quotes_text}"

       
        return "Sorry, I didn’t understand that."
