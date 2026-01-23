import pytest


@pytest.fixture
def set_up(): # эта функция будет выполнятся перед всеми методами, принимающими её название в качестве аргумента
    print("Вход в систему выполнен")


def test_sending_mail_1(set_up):
    print("Письмо отправлено")


def test_sending_mail_2(set_up):
    print("Письмо отправлено")