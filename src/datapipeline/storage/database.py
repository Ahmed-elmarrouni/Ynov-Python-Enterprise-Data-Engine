from sqlalchemy import Column, String, Integer, Float, DateTime, Index, create_engine
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from contextlib import contextmanager

DATABASE_URL = "postgresql://user:password@localhost:5433/datapipeline"
engine = create_engine(DATABASE_URL, pool_size=10, max_overflow=20)  # [cite: 26]
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class ProductTable(Base):
    __tablename__ = "products"
    product_id = Column(String, primary_key=True)
    name = Column(String)
    quantity = Column(Integer)  # [cite: 28]
    price = Column(Float)
    origin_country_code = Column(String)  # [cite: 28]

    # Requirement: Index creation [cite: 26]
    __table_args__ = (Index("idx_product_id", "product_id"),)


def init_db():
    """Requirement: Initialize schema and indices [cite: 26]"""
    Base.metadata.create_all(engine)


@contextmanager
def get_db():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()  # [cite: 26]
        raise
    finally:
        db.close()


def bulk_insert_products(db: Session, products: list):
    """Requirement: Bulk insert operations [cite: 26]"""
    db.bulk_save_objects(products)
