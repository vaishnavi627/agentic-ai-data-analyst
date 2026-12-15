from database.connection import Base, engine

def initialize_database():
    Base.metadata.create_all(bind=engine)
