from edurag_database_connection import edu_engine
from edurag_models import Base

def initialize_tables():
    Base.metadata.create_all(bind=edu_engine)

if __name__ == "__main__":
    initialize_tables()
