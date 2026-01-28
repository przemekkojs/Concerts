from db import Base, engine
import os

if __name__ == '__main__':
    if not os.path.exists('db/concerts.db'):
        print("Creating database...")
        Base.metadata.create_all(engine)
        print("Database created.")
    else:
        print("Database already exists.")
