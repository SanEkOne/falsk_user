from dataclasses import dataclass
from typing import List

@dataclass
class User:
    id: int
    login: str
    password: str

class UserModel:
    def __init__(self):
        self._users: List[User] = []
        self._next_id = 1

    def regUser(self, login: str, password: str) -> bool:
        login = login.strip()
        password = password.strip()

        if not login or not password:
            return False

        for user in self._users:
            if user.login == login:
                return False

        new_user = User(id=self._next_id, login=login, password=password)

        self._users.append(new_user)
        self._next_id += 1

        return True

    def authUser(self, login: str, password: str) -> User | None:
        for user in self._users:
            if user.login == login and user.password == password:
                return user
        return None