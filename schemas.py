from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    phone: str
    name: str
    email: EmailStr
    role: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Society Schemas
class SocietyBase(BaseModel):
    name: str
    address: str
    city: str
    state: str
    pincode: str

class SocietyCreate(SocietyBase):
    pass

class SocietyResponse(SocietyBase):
    id: int
    total_apartments: int
    total_buildings: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Building Schemas
class BuildingBase(BaseModel):
    name: str
    floors: int
    units_per_floor: int

class BuildingCreate(BuildingBase):
    society_id: int

class BuildingResponse(BuildingBase):
    id: int
    society_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Apartment Schemas
class ApartmentBase(BaseModel):
    unit: str
    floor: int
    status: str
    owner: Optional[str] = None
    area: str

class ApartmentCreate(ApartmentBase):
    society_id: int
    building_id: int

class ApartmentUpdate(BaseModel):
    status: str
    owner: Optional[str] = None

class ApartmentResponse(ApartmentBase):
    id: int
    society_id: int
    building_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Role Schemas
class RoleBase(BaseModel):
    name: str
    permissions: List[str]

class RoleCreate(RoleBase):
    pass

class RoleResponse(RoleBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Permission Schemas
class PermissionBase(BaseModel):
    permission_name: str
    granted: bool

class PermissionResponse(PermissionBase):
    id: int
    user_id: int
    
    class Config:
        from_attributes = True

# Audit Log Schemas
class AuditLogBase(BaseModel):
    action: str
    details: str

class AuditLogResponse(AuditLogBase):
    id: int
    user_id: Optional[int]
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Auth Schemas
class LoginRequest(BaseModel):
    phone: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse
