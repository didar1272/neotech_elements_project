from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_sync_db, get_asyncpg_connection
from app.schemas import InventoryLog, InventoryLogCreate
from app.crud.inventory_log import inventory_log_crud
from app.crud.chemical import chemical_crud
from typing import List
import asyncpg

router = APIRouter(prefix="/chemicals", tags=["inventory-logs"])

@router.post("/{chemical_id}/log", response_model=InventoryLog, status_code=status.HTTP_201_CREATED)
def create_inventory_log(
    chemical_id: int, 
    log: InventoryLogCreate, 
    db: Session = Depends(get_sync_db)
):
    """Create a log entry (ORM)"""
    chemical = chemical_crud.get_by_id(db, chemical_id)
    if not chemical:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chemical not found"
        )
    
    return inventory_log_crud.create(db, chemical_id, log)

@router.get("/{chemical_id}/logs", response_model=List[dict])
async def read_chemical_logs(
    chemical_id: int, 
    conn: asyncpg.Connection = Depends(get_asyncpg_connection)
):
    """Read all logs for a chemical (asyncpg)"""
    chemical = await chemical_crud.get_by_id_asyncpg(conn, chemical_id)
    if not chemical:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chemical not found"
        )
    
    return await inventory_log_crud.get_logs_by_chemical_asyncpg(conn, chemical_id)