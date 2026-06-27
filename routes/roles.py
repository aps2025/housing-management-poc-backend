from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Role, AuditLog
from schemas import RoleCreate, RoleResponse

router = APIRouter()

@router.post("/", response_model=RoleResponse)
def create_role(role: RoleCreate, db: Session = Depends(get_db)):
    db_role = db.query(Role).filter(Role.name == role.name).first()
    if db_role:
        raise HTTPException(status_code=400, detail="Role already exists")
    
    db_role = Role(name=role.name, permissions=role.permissions)
    db.add(db_role)
    db.commit()
    db.refresh(db_role)
    
    audit = AuditLog(
        action="CREATE_ROLE",
        details=f"Role {role.name} created",
        status="success"
    )
    db.add(audit)
    db.commit()
    
    return db_role

@router.get("/", response_model=list[RoleResponse])
def get_roles(db: Session = Depends(get_db)):
    return db.query(Role).all()

@router.get("/{role_id}", response_model=RoleResponse)
def get_role(role_id: int, db: Session = Depends(get_db)):
    role = db.query(Role).filter(Role.id == role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    return role

@router.put("/{role_id}", response_model=RoleResponse)
def update_role(role_id: int, role_update: RoleCreate, db: Session = Depends(get_db)):
    role = db.query(Role).filter(Role.id == role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    
    role.name = role_update.name
    role.permissions = role_update.permissions
    
    db.commit()
    db.refresh(role)
    
    audit = AuditLog(
        action="UPDATE_ROLE",
        details=f"Role {role.name} updated",
        status="success"
    )
    db.add(audit)
    db.commit()
    
    return role

@router.delete("/{role_id}")
def delete_role(role_id: int, db: Session = Depends(get_db)):
    role = db.query(Role).filter(Role.id == role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    
    db.delete(role)
    db.commit()
    
    audit = AuditLog(
        action="DELETE_ROLE",
        details=f"Role {role.name} deleted",
        status="success"
    )
    db.add(audit)
    db.commit()
    
    return {"message": "Role deleted"}
