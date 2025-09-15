from database import engine
from models import Base
from seed_data import create_sample_products

def init_db():
    """Initialize database with tables and sample data"""
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully!")
    
    # Create sample data
    create_sample_products()

if __name__ == "__main__":
    init_db()
