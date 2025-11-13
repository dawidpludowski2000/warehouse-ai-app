from passlib.context import CryptContext   #klasa do szyfrowania haseł, wie jakim algorytmem hashować, jak potem porównać
from sqlalchemy.util import deprecated

# pdw_context=główny 'operator do haseł'
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")  #używanie algorytmu bcrypt, deprecated-kompatybilność do innych haseł

class Hasher:

    #@staticmethod, ta metoda nie potrzebuje self
    @staticmethod
    def hash_password(password: str) -> str:
        return pwd_context.hash(password)

    @staticmethod                                  # "->": jakiego typu wartość ma być zwracana
    def verify_password(plain_password: str, hashed_password: str) -> bool:  #plain: wpisane,  hashed: hash z bazy
        return pwd_context.verify(plain_password, hashed_password)  #sprawdzam czy hasło pasuje do hasha