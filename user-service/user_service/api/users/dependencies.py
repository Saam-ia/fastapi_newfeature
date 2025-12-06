from user_service.api.users.services import UserService, BeanieUserService


def get_user_service() -> UserService:
    """Returns a UserService object"""
    return UserService()


def get_beanie_user_service() -> BeanieUserService:
    """Returns a BeanieUserService object"""
    return BeanieUserService()
