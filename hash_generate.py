import streamlit_authenticator as stauth

credentials = {
    "usernames": {
        "admin": {
            "email": "admin@email.com",
            "name": "Admin",
            "password": "admin123"
        }
    }
}

hashed_credentials = stauth.Hasher().hash_passwords(credentials)

print(hashed_credentials)