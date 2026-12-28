from user_backend.models.user import User


def test_user_orm_model():
    user = User(name = "Zhenya", age = 19, male = True)
    assert user.name == "Zhenya"
    assert user.age == 19
    assert user.male is True
