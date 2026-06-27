from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Society, AuditLog
from schemas import SocietyCreate, SocietyResponse

router = APIRouter()

@router.post("/", response_model=SocietyResponse)
def create_society(society: SocietyCreate, db: Session = Depends(get_db)):
    db_society = db.query(Society).filter(Society.name == society.name).first()
    if db_society:
        raise HTTPException(status_code=400, detail="Society already exists")
    
    db_society = Society(**society.dict())
    db.add(db_society)
    db.commit()
    db.refresh(db_society)
    
    audit = AuditLog(
        action="CREATE_SOCIETY",
        details=f"Society {society.name} created",
        status="success"
    )
    db.add(audit)
    db.commit()
    
    return db_society

@router.get("/", response_model=list[SocietyResponse])
def get_societies(db: Session = Depends(get_db)):
    return db.query(Society).all()

@router.get("/{society_id}", response_model=SocietyResponse)
def get_society(society_id: int, db: Session = Depends(get_db)):
    society = db.query(Society).filter(Society.id == society_id).first()
    if not society:
        raise HTTPException(status_code=404, detail="Society not found")
    return society

@router.put("/{society_id}", response_model=SocietyResponse)
def update_society(society_id: int, society_update: SocietyCreate, db: Session = Depends(get_db)):
    society = db.query(Society).filter(Society.id == society_id).first()
    if not society:
        raise HTTPException(status_code=404, detail="Society not found")
    
    for key, value in society_update.dict().items():
        setattr(society, key, value)
    
    db.commit()
    db.refresh(society)
    
    audit = AuditLog(
        action="UPDATE_SOCIETY",
        details=f"Society {society.name} updated",
        status="success"
    )
    db.add(audit)
    db.commit()
    
    return society

@router.delete("/{society_id}")
def delete_society(society_id: int, db: Session = Depends(get_db)):
    society = db.query(Society).filter(Society.id == society_id).first()
    if not society:
        raise HTTPException(status_code=404, detail="Society not found")
    
    db.delete(society)
    db.commit()
    
    audit = AuditLog(
        action="DELETE_SOCIETY",
        details=f"Society {society.name} deleted",
        status="success"
    )
    db.add(audit)
    db.commit()
    
    return {"message": "Society deleted"}
