from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Apartment, AuditLog
from schemas import ApartmentCreate, ApartmentResponse, ApartmentUpdate

router = APIRouter()

@router.post("/", response_model=ApartmentResponse)
def create_apartment(apartment: ApartmentCreate, db: Session = Depends(get_db)):
    db_apartment = Apartment(**apartment.dict())
    db.add(db_apartment)
    db.commit()
    db.refresh(db_apartment)
    
    audit = AuditLog(
        action="CREATE_APARTMENT",
        details=f"Apartment {apartment.unit} created",
        status="success"
    )
    db.add(audit)
    db.commit()
    
    return db_apartment

@router.get("/", response_model=list[ApartmentResponse])
def get_apartments(society_id: int = None, db: Session = Depends(get_db)):
    query = db.query(Apartment)
    if society_id:
        query = query.filter(Apartment.society_id == society_id)
    return query.all()

@router.get("/{apartment_id}", response_model=ApartmentResponse)
def get_apartment(apartment_id: int, db: Session = Depends(get_db)):
    apartment = db.query(Apartment).filter(Apartment.id == apartment_id).first()
    if not apartment:
        raise HTTPException(status_code=404, detail="Apartment not found")
    return apartment

@router.put("/{apartment_id}", response_model=ApartmentResponse)
def update_apartment(apartment_id: int, apartment_update: ApartmentUpdate, db: Session = Depends(get_db)):
    apartment = db.query(Apartment).filter(Apartment.id == apartment_id).first()
    if not apartment:
        raise HTTPException(status_code=404, detail="Apartment not found")
    
    for key, value in apartment_update.dict(exclude_unset=True).items():
        setattr(apartment, key, value)
    
    db.commit()
    db.refresh(apartment)
    
    audit = AuditLog(
        action="UPDATE_APARTMENT",
        details=f"Apartment {apartment.unit} status updated to {apartment.status}",
        status="success"
    )
    db.add(audit)
    db.commit()
    
    return apartment

@router.delete("/{apartment_id}")
def delete_apartment(apartment_id: int, db: Session = Depends(get_db)):
    apartment = db.query(Apartment).filter(Apartment.id == apartment_id).first()
    if not apartment:
        raise HTTPException(status_code=404, detail="Apartment not found")
    
    db.delete(apartment)
    db.commit()
    
    audit = AuditLog(
        action="DELETE_APARTMENT",
        details=f"Apartment {apartment.unit} deleted",
        status="success"
    )
    db.add(audit)
    db.commit()
    
    return {"message": "Apartment deleted"}
