from uuid import UUID
from app.domain.entities.user import User
from app.domain.ports.user_repository import IUserRepository


class GetCurrentUserUseCase:
    def __init__(self, user_repository: IUserRepository):
        self.user_repository = user_repository

    async def execute(self, user_id: UUID) -> User:
        user = await self.user_repository.get_by_id(user_id)
        if not user:
            raise ValueError("User not found")
        return user