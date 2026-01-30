from src.clients.base_client import BaseClient

class UserClient(BaseClient):

    def create_user(self, payload):
        return self.post("/posts", payload)

    def get_user(self, user_id):
        return self.get(f"/posts/{user_id}")

    def delete_user(self, user_id):
        return self.delete(f"/posts/{user_id}")
