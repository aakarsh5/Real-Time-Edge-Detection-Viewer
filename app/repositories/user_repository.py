# CRUD Functions For All The Users
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.user import User


class UserRepository:

    def __init__(self, session:Session) -> None:
        self.session = session

    # Add User In Database
    def add_user(self, name, email, password_hash):

        existing_user = self.session.scalar(
            select(User).where(User.email.ilike(email))
        )

        if existing_user:
            return False

        new_user = User(
            name= name,
            email= email,
            password_hash = password_hash
        )

        self.session.add(new_user)
        self.session.commit()

        return True
    
    # Search User
    def get_user(self, name = None, email = None):

        if name is not None:
            statement = select(User).where(User.name.ilike(name))
        elif email is not None:
           statement = select(User).where(User.email.ilike(email))
        else:
            return []
        users = self.session.scalars(statement).all()
        return users

    # Get All Users
    def get_all_users(self):

        statement = select(User)
        return self.session.scalars(statement).all()

    # Update User In Database
    def update_user(self, user_id, name = None, email = None):

        # Get Users
        user = self.session.get(User,user_id)

        if user is None:
            return "not_found"

        if email is not None:
            existing_user = self.session.scalar(
                select(User).where(
                    User.email.ilike(email),
                    User.id != id
                )
            )
            if existing_user:
                return "email_exists"
            user.email = email

        if name is not None:
            user.name = name
        self.session.commit()

        return True

    # Delete User
    def delete_user(self, user_id):

        user = self.session.get(User,user_id)

        if user is None:
            return False

        self.session.delete(user)
        self.session.commit()

        return True


