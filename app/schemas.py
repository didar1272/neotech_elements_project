from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List, Literal

# Chemical schemas
class ChemicalBase(BaseModel):
    name: str = Field(..., description="Chemical name")
    cas_number: str = Field(..., description="CAS Registry Number")
    quantity: float = Field(..., ge=0, description="Quantity in stock")
    unit: str = Field(..., description="Unit of measurement")

class ChemicalCreate(ChemicalBase):
    pass

class ChemicalUpdate(BaseModel):
    name: Optional[str] = None
    cas_number: Optional[str] = None
    quantity: Optional[float] = Field(None, ge=0)
    unit: Optional[str] = None

class Chemical(ChemicalBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

# Inventory Log schemas
class InventoryLogBase(BaseModel):
    action_type: Literal["add", "remove", "update"]
    quantity: float = Field(..., description="Quantity involved in the action")

class InventoryLogCreate(InventoryLogBase):
    pass

class InventoryLog(InventoryLogBase):
    id: int
    chemical_id: int
    timestamp: datetime
    
    class Config:
        from_attributes = True

# Response schemas
class ChemicalWithLogs(Chemical):
    inventory_logs: List[InventoryLog] = []