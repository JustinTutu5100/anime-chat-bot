# seed.py
from services.data_service import init_db, seed_data

init_db()
seed_data()
print("Database initialized and seeded!")
