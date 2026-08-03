from backend.app.database import SessionLocal
from backend.app.models import Admin
from backend.app.utils.security import hash_password


db = SessionLocal()

super_admin = Admin(
    admin_id="A001",
    first_name="PRAGNA",
    last_name="REDDY",
    email="pragnachinni0711@gmail.com",
    phone_number="9347603214",
    password_hash=hash_password("Admin@123"),
    role="SUPER_ADMIN"
)

db.add(super_admin)
db.commit()

db.close()

print("SUPER ADMIN created successfully")