import pytest
from pydantic import ValidationError
from user_backend.schemas.user import CreateUser, UserInfo, UpdateUser


def test_create_user_valid():
    user = CreateUser(name = "Zhenya", age = 19)
    assert user.name == "Zhenya"
    assert user.age == 19
    assert user.male is True


def test_create_user_invalid_age():
    with pytest.raises(ValidationError):
        CreateUser(name = "Zhenya", age = "not_age")


def test_user_info():
    info = UserInfo(id = 1, name = "Evgeniy", age = 19, male = True)
    assert info.id == 1
    assert info.name == "Evgeniy"
    assert info.age == 19
    assert info.male is True


def test_update_user_partial():
    upd = UpdateUser(age=20)
    assert upd.age == 20
    assert upd.name is None
