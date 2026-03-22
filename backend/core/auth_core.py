import re
from database.data import load_users, save_users
from classes.Error import InputError, AccessError








def validate_session_token(session_token, csrf_token = None):
    users_dictionary = load_users()
    for user_obj in users_dictionary.values():
        if csrf_token is None:
            if user_obj.session_token == session_token:
                return True
        else:
            if user_obj.session_token == session_token and user_obj.csrf_token == csrf_token:
                return True
    return False
'''
def validate_csrf_token(csrf_token):
    users_dictionary = load_users()
    for user_obj in users_dictionary.values():
        if user_obj.csrf_token == csrf_token:
            return True
    return False








def authorise_user(session_token, csrf_token):
    user_dictionary = load_users()
    for u in user_dictionary.values():
        if u.session_token == session_token and u.csrf_token == csrf_token:
            return True
    raise AccessError("Invalid session token or CSRF token")


'''
"""
    if not session_token or not csrf_token:
        raise AccessError("Missing session token or CSRF")
    if not validate_session_token(session_token):
        raise AccessError("Invalid session token")
    if not validate_csrf_token(csrf_token):
        raise AccessError("Invalid CSRF token")
    valid_csrf_token = validate_csrf_token(csrf_token)
    valid_session_token = validate_session_token(session_token)




    #valid_session_token
    #valid_csrf_token
   




    # TODO: Check both tokens match a valid user session
    return True  # Currently allows all requests
"""




def map_session_token_to_email(target_session_token):
    """func mapping the session token to registered user email"""
    users_dictionary = load_users()
    for email, user_obj in users_dictionary.items():
        if user_obj.session_token == None:
            continue




        if user_obj.session_token == target_session_token:
            return email
    else:
        raise InputError(f"Session token '{target_session_token}' not found")









