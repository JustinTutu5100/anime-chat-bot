from sqlalchemy import text
from services.database import SessionLocal

session = SessionLocal()


session.execute(text("ALTER TABLE animes ADD COLUMN description TEXT"))
session.commit()
session.close()

print("✅ 'description' column added to 'animes' table.")
