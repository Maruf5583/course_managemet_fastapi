from app.core.database import SessionLocal
from app.core.security import hash_password
from app.models.role import Role
from app.models.user import User

db = SessionLocal()

# Seed Roles
role_names = ["admin", "teacher", "student", "staff"]
role_map = {}

for name in role_names:
    role = db.query(Role).filter(Role.name == name).first()
    if not role:
        role = Role(name=name, description=f"{name.capitalize()} role")
        db.add(role)
        db.commit()
        db.refresh(role)
    role_map[name] = role
    print(f"✅ Role '{name}' ready")

# Seed Admin User
admin_email = "admin@example.com"
existing_admin = db.query(User).filter(User.email == admin_email).first()

if not existing_admin:
    admin = User(
        name="Super Admin",
        email=admin_email,
        password=hash_password("Admin@1234"),
        role_id=role_map["admin"].id,
        is_active=True
    )
    db.add(admin)
    db.commit()
    print("✅ Admin user created")
    print("   Email   : admin@example.com")
    print("   Password: Admin@1234")
else:
    print("ℹ️  Admin user already exists")

db.close()
print("\n🎉 Seeding complete!")