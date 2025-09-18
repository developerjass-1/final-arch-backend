class UserFactory:
    @staticmethod
    def create_user(username, email):
        return {"username": username, "email": email}
