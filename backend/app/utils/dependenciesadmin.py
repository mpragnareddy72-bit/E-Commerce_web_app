from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app import models
from backend.app.utils.jwt import verify_access_token


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/admin/login"
)


def get_current_admin(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):

    try:
        payload = verify_access_token(token)

        email = payload.get("sub")

        if email is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )


    admin = db.query(models.Admin).filter(
        models.Admin.email == email
    ).first()


    if admin is None:
        raise HTTPException(
            status_code=401,
            detail="Admin not found"
        )


    return admin