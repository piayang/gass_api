import sys
from getpass import getpass

from sqlalchemy import select

from app.core.security import hash_password
from app.db.database import SessionLocal
from app.models import User


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python -m app.scripts.set_password <user_name>")
        sys.exit(1)

    user_name = sys.argv[1]
    new_password = getpass("New password: ")
    confirm_password = getpass("Confirm password: ")

    if new_password != confirm_password:
        print("Passwords do not match")
        sys.exit(1)
    if len(new_password) < 8:
        print("Password must be at least 8 characters")
        sys.exit(1)

    with SessionLocal() as db:
        user = db.scalar(select(User).where(User.user_name == user_name))
        if user is None:
            print(f"User '{user_name}' not found")
            sys.exit(1)

        user.user_password = hash_password(new_password)
        db.commit()

    print(f"Password updated for '{user_name}'")


if __name__ == "__main__":
    main()