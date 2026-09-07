# CRUD Functions For All The Users
from pathlib import Path
import json

class UserRepository:

    def __init__(self) -> None:
        self.data_dir = Path("data")
        self.users_file = self.data_dir/"users.json"

        self._initialize_users_file()

    # Initialize User Database
    def _initialize_users_file(self):

        self.data_dir.mkdir(parents=True, exist_ok=True)

        if not self.users_file.exists():
            with self.users_file.open("w", encoding="utf-8") as file:
                json.dump({"users":[]}, file, indent= 4)

    # Add User In Database
    def add_user(self, name, email):

        # Get ID
        with self.users_file.open("r", encoding='utf-8') as file:
            data = json.load(file)
            users = data['users']

        if not self.verify_email(email):
            return False

        max_id = 0
        if users:
            max_id = max(user['id'] for user in users)

        new_user = {
            "id": max_id + 1,
            "name": name,
            "email":email
        }
        # Add User In Database
        users.append(new_user)
        with self.users_file.open("w", encoding='utf-8') as file:
            json.dump(data, file, indent=4)
        return True

    # Search User
    def get_user(self, name = None, email = None)-> list:

        with self.users_file.open("r", encoding='utf-8') as file:
            data = json.load(file)
            users = data["users"]

        if name is not None:
            return  [
                user for user in users
                if user['name'].lower() == name.lower()
            ]
        elif email is not None:
            return [
                user for user in users
                if user['email'].lower() == email.lower()
            ]

        return []

    # Get All Users
    def get_all_users(self):
        with self.users_file.open("r", encoding='utf-8') as file:
            data = json.load(file)
        users = data['users']

        return users

    # Update User In Database
    def update_user(self, id, name = None, email = None):

        # Get Users
        with self.users_file.open("r", encoding='utf-8') as file:
            data = json.load(file)
            users = data["users"]
        user_found = False

        for user in users:
            if user["id"] == id:
                user_found = True
                if email is not None:
                    if not self.verify_email(email, id):
                        return "email_exist"
                    user["email"] = email
                        
                if name is not None:
                    user["name"] = name
                break

        if not user_found:
            return "not_found"
        with self.users_file.open("w", encoding='utf-8') as file:
            json.dump(data, file, indent= 4)
        return True

        # Check email is unique
    def verify_email(self, email, id = None) -> bool:

        with self.users_file.open('r', encoding='utf-8') as file:
            data = json.load(file)
            users = data['users']

        for user in users:
            if user['id'] != id and user['email'].lower() == email.lower():
                print("Email already exist")
                return False

        return True

    # Delete User
    def delete_user(self, id)-> bool:
        # Load all the users
        with self.users_file.open("r", encoding='utf-8') as file:
            data = json.load(file)
            users = data['users']

        target_user = None
        for user in users:
            if user['id'] == id:
                target_user = user

        if target_user is None:
            return False
        else:
            users.remove(target_user)

        with self.users_file.open("w", encoding='utf-8') as file:
            json.dump(data, file, indent=4)
        return True


