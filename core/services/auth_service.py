from core.repositories.ldap_repository import LDAPRepository

class AuthService:
    def __init__(self):
        self.repo = LDAPRepository()

    def login(self, username, password):
        return self.repo.authenticate(username, password)
