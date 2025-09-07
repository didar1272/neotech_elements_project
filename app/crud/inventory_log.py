from sqlalchemy.orm import Session
from app.models import InventoryLog, Chemical
from app.schemas import InventoryLogCreate
from typing import List
import asyncpg

class InventoryLogCRUD:
    @staticmethod
    def create(db: Session, chemical_id: int, log: InventoryLogCreate) -> InventoryLog:
        db_log = InventoryLog(
            chemical_id=chemical_id,
            **log.model_dump()
        )
        db.add(db_log)
        db.commit()
        db.refresh(db_log)
        return db_log
    
    @staticmethod
    async def get_logs_by_chemical_asyncpg(conn: asyncpg.Connection, chemical_id: int) -> List[dict]:
        query = """
        SELECT il.id, il.chemical_id, il.action_type, il.quantity, il.timestamp,
               c.name as chemical_name
        FROM inventory_logs il
        JOIN chemicals c ON il.chemical_id = c.id
        WHERE il.chemical_id = $1
        ORDER BY il.timestamp DESC
        """
        results = await conn.fetch(query, chemical_id)
        return [dict(row) for row in results]

inventory_log_crud = InventoryLogCRUD()