from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_sync_db, get_asyncpg_connection
from app.schemas import Chemical, ChemicalCreate, ChemicalUpdate
from app.crud.chemical import chemical_crud
from typing import List
import asyncpg

router = APIRouter(prefix="/chemicals", tags=["chemicals"])

@router.post("/", response_model=Chemical, status_code=status.HTTP_201_CREATED)
def create_chemical(
    chemical: ChemicalCreate, 
    db: Session = Depends(get_sync_db)
):
    """Create a new chemical (ORM)"""
    try:
        return chemical_crud.create(db, chemical)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error creating chemical: {str(e)}"
        )

@router.get("/", response_model=List[Chemical])
def read_chemicals(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_sync_db)
):
    """Read all chemicals (ORM)"""
    return chemical_crud.get_all(db, skip=skip, limit=limit)

@router.get("/{chemical_id}", response_model=dict)
async def read_chemical(
    chemical_id: int, 
    conn: asyncpg.Connection = Depends(get_asyncpg_connection)
):
    """Read chemical by id (asyncpg)"""
    chemical = await chemical_crud.get_by_id_asyncpg(conn, chemical_id)
    if not chemical:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chemical not found"
        )
    return chemical

@router.put("/{chemical_id}", response_model=Chemical)
def update_chemical(
    chemical_id: int, 
    chemical_update: ChemicalUpdate, 
    db: Session = Depends(get_sync_db)
):
    """Update a chemical (ORM)"""
    chemical = chemical_crud.update(db, chemical_id, chemical_update)
    if not chemical:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chemical not found"
        )
    return chemical

@router.delete("/{chemical_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_chemical(
    chemical_id: int, 
    db: Session = Depends(get_sync_db)
):
    """Delete a chemical (ORM)"""
    if not chemical_crud.delete(db, chemical_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chemical not found"
        )