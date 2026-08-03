from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app import models
from backend.app.schemas.admin import AdminCreate, AdminResponse,AdminLogin,TokenResponse
from backend.app.utils.security import (
    hash_password,
    verify_password
)

from backend.app.utils.jwt import create_access_token
from backend.app.utils.dependenciesadmin import get_current_admin


router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

@router.post(
    "/register",
    response_model=AdminResponse,
    status_code=201
)
def create_admin(
    
    admin_data: AdminCreate,
    db: Session = Depends(get_db),
    current_admin: models.Admin = Depends(get_current_admin)
):
    if current_admin.role != "SUPER_ADMIN":
        raise HTTPException(
            status_code=403,
            detail="Only SUPER_ADMIN can create admins"
        )

    existing_admin = db.query(models.Admin).filter(
        models.Admin.email == admin_data.email
    ).first()


    if existing_admin:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )


    new_admin = models.Admin(
        admin_id="A002",
        first_name=admin_data.first_name,
        last_name=admin_data.last_name,
        email=admin_data.email,
        phone_number=admin_data.phone_number,
        password_hash=hash_password(admin_data.password),
        role=admin_data.role
    )


    db.add(new_admin)
    db.commit()
    db.refresh(new_admin)


    return new_admin

@router.post(
    "/login",
    response_model=TokenResponse
)
def admin_login(
    admin_data: AdminLogin,
    db: Session = Depends(get_db)
):

    admin = db.query(models.Admin).filter(
        models.Admin.email == admin_data.email
    ).first()


    if not admin:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )


    password_valid = verify_password(
        admin_data.password,
        admin.password_hash
    )


    if not password_valid:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )


    token = create_access_token(
        {
            "sub": admin.email,
            "role": admin.role
        }
    )


    return {
        "access_token": token,
        "token_type": "bearer"
    }