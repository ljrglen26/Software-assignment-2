



from typing import Optional, Dict, Any
from werkzeug.security import generate_password_hash, check_password_hash
import os
import secrets




class User:
    def __init__(
        self,
        email: str,
        name: str,
        password: Optional[str] = None,
        password_hash: Optional[str] = None,
        session_token: Optional[str] = None,
        salt: Optional[str] = None,
        csrf_token: Optional[str] = None,
    ):
        """Initialise new user instance."""
        self.__email = email
        self.__name = name




        # Generate a per-user salt if not provided
        self.salt = salt or os.urandom(16).hex()




        if password is not None:
            if password.strip() == "":
                raise ValueError("Password cannot be empty")
            self.__password = generate_password_hash(password + self.salt)
        elif password_hash:
            self.__password = password_hash
        else:
            raise ValueError("Either password or password_hash must be provided")




        self.__session_token = self.__generate_token() if session_token is None else session_token
       
        self.__csrf_token = csrf_token if csrf_token is not None else None




    # private: Generate secure hexadecimal token
    def __generate_token(self) -> str:
        secure_token = secrets.token_hex(16)
        return secure_token
   
    def generate_csrf_token(self) -> str:
        return self.__generate_token()




    # public: Init user session
    def initiate_user_session(self):
        self.__session_token = self.__generate_token()
        self.__csrf_token = self.__generate_token()
        return self.__session_token, self.__csrf_token




    # public: Remove user session
    def revoke_user_session(self):
        self.__session_token = None
        self.__csrf_token = None




    # public: Verify password input
    def verify_password(self, password_input: str) -> bool:
        return check_password_hash(self.__password, password_input + self.salt)




    # public: Session Token Property
    @property
    def session_token(self):
        return self.__session_token




    # CSRF token property getter
    @property
    def csrf_token(self):
        return self.__csrf_token




    # public: Email Property
    @property
    def email(self):
        return self.__email




    @email.setter
    def email(self, new_email):
        self.__email = new_email




    # public: Name Property
    @property
    def name(self):
        return self.__name




    @name.setter
    def name(self, new_name):
        self.__name = new_name




    # public: convert from object -> dict
    def to_dict(self) -> Dict[str, Any]:
        return {
            "email": self.__email,
            "name": self.__name,
            "password_hash": self.__password,
            "session_token": self.__session_token,
            "salt": self.salt,
            "csrf_token": self.__csrf_token,
        }




    # public: cls() used in database/data.py to convert JSON -> in-memory user object
    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        return cls(
            email=data["email"],
            name=data["name"],
            password_hash=data["password_hash"],
            salt=data["salt"],
            session_token=data.get("session_token"),
            csrf_token=data.get("csrf_token"),
        )









