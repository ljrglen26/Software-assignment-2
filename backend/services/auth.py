from classes.User import User
from classes.Error import InputError, AccessError
from database.data import load_users, save_users
import re
import html




email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'




def sanitise_email(email):
    if not isinstance(email, str):
        raise InputError("Email must be a string")
    email = email.strip()  # trim whitespace
    if len(email) < 5:
        raise InputError("Email must be at least 5 characters long")
    if len(email) > 254:
        raise InputError("Email must be at most 254 characters long")
    if not re.match(email_regex, email):
        raise InputError("Invalid email format")
    if '..' in email:
        raise InputError("Email cannot contain consecutive dots")
    if email.startswith('.') or email.endswith('.'):
        raise InputError("Email cannot start or end with a dot")
    if " " in email:
        raise InputError("Email cannot contain spaces")
    return email.lower()








def sanitise_password(password):
    if not isinstance(password, str):
        raise InputError("Password must be a string")
    if len(password) < 8:
        raise InputError("Password must be at least 8 characters long")
    if len(password) > 50:
        raise InputError("Password must be at most 50 characters long")
    if not re.search(r'[A-Z]', password):
        raise InputError("Password must contain at least one uppercase letter")
    if not re.search(r'[a-z]', password):
        raise InputError("Password must contain at least one lowercase letter")
    if not re.search(r'[0-9]', password):
        raise InputError("Password must contain at least one digit")
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        raise InputError("Password must contain at least one special character")
    if " " in password:
        raise InputError("Password cannot contain spaces")
    return password




def sanitise_name(name):
    if not isinstance(name, str):
        raise InputError("Name must be a string")
    name = name.strip()




    if len(name) == 0:
        raise InputError("Name cannot be empty")




   
    name = re.sub(r'javascript', ' ', name)
    name = re.sub(r'\x00', '', name)
    name = re.sub(r'on\w+\s*=', '', name)  # collapse multiple spaces
    name = re.sub(r'[!@#$%^&*(),.?":{}|<>]', "", name)
    name = re.sub(r'http', '', name)




    name = name.strip()




    if len(name) > 50:
        raise InputError("Name must be at most 50 characters long")




    return name
   








def auth_register_user(email, password, name):
    if email is None or password is None or name is None:
        raise InputError("Email, password, and name must be provided")




    safe_email = html.escape(sanitise_email(email))
    safe_password = sanitise_password(password)
    safe_name = html.escape(sanitise_name(name))




    users = load_users()
    if safe_email in users:
        raise InputError("Email already exists")
   
   




    new_user = User(safe_email, safe_name, safe_password)
    users[safe_email] = new_user




    session_token, csrf_token = new_user.initiate_user_session()
    save_users(users)




    return session_token, csrf_token




def auth_login_user(email, password):
    if email is None or password is None:
        raise InputError("Email and password must be provided")




    safe_email = sanitise_email(email)




    if not isinstance(password, str):
        raise InputError("Password must be a string")




    users = load_users()
    if safe_email not in users or not users[safe_email].verify_password(password):
        raise AccessError("Invalid email or password")




    session_token, csrf_token = users[safe_email].initiate_user_session()
    save_users(users)
    return session_token, csrf_token








def auth_logout_user(session_token):
    users = load_users()
    for u in users.values():
        if u.session_token == session_token:
            u.revoke_user_session()
            save_users(users)
            return
    raise AccessError("No session token found")





