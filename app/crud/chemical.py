from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import Chemical
from app.schemas import ChemicalCreate, ChemicalUpdate
from typing import List, Optional
import asyncpg

class ChemicalCRUD:
    @staticmethod
    def create(db: Session, chemical: ChemicalCreate) -> Chemical:
        """Create chemical using ORM"""
        db_chemical = Chemical(**chemical.model_dump())
        db.add(db_chemical)
        db.commit()
        db.refresh(db_chemical)
        return db_chemical
    
    @staticmethod
    def get_all(db: Session, skip: int = 0, limit: int = 100) -> List[Chemical]:
        """Get all chemicals using ORM"""
        return db.query(Chemical).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_by_id(db: Session, chemical_id: int) -> Optional[Chemical]:
        """Get chemical by ID using ORM"""
        return db.query(Chemical).filter(Chemical.id == chemical_id).first()

    @staticmethod
    async def get_by_id_asyncpg(conn: asyncpg.Connection, chemical_id: int) -> Optional[dict]:
        """Get chemical by ID using asyncpg"""
        query = """
        SELECT id, name, cas_number, quantity, unit, created_at, updated_at
        FROM chemicals 
        WHERE id = $1
        """
        result = await conn.fetchrow(query, chemical_id)
        return dict(result) if result else None
    
    @staticmethod
    def update(db: Session, chemical_id: int, chemical_update: ChemicalUpdate) -> Optional[Chemical]:
        """Update chemical using ORM"""
        db_chemical = db.query(Chemical).filter(Chemical.id == chemical_id).first()
        if not db_chemical:
            return None
        
        update_data = chemical_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_chemical, field, value)
        
        db.commit()
        db.refresh(db_chemical)
        return db_chemical
    
    @staticmethod
    def delete(db: Session, chemical_id: int) -> bool:
        """Delete chemical using ORM"""
        db_chemical = db.query(Chemical).filter(Chemical.id == chemical_id).first()
        if not db_chemical:
            return False
        
        db.delete(db_chemical)
        db.commit()
        return True

chemical_crud = ChemicalCRUD()