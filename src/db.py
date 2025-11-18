from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, ForeignKey, func
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
import os

DATABASE_URL = os.getenv('DATABASE_URL','sqlite:///./data/rag.db')

engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
Base = declarative_base()

class Document(Base):
    __tablename__ = 'documents'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=True)
    source = Column(String(1024), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    chunks = relationship('Chunk', back_populates='document', cascade='all, delete-orphan')

class Chunk(Base):
    __tablename__ = 'chunks'
    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(Integer, ForeignKey('documents.id', ondelete='CASCADE'))
    chunk_id = Column(Integer)
    text = Column(Text)
    metadata = Column(Text)  # JSON serialized metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    document = relationship('Document', back_populates='chunks')

def init_db():
    Base.metadata.create_all(bind=engine)
