# pip install bcrypt pyotp qrcode pillow
import bcrypt
import pyotp
import re
import qrcode

class SecureAuth:
    PEPPER_VALUE = "SERVER_PEPPER_KEY"

    def __init__(self):
        self.users = {}

    def _strong(self, pwd):
        return (len(pwd) >= 8 and
                re.search(r"[a-z]", pwd) and
                re.search(r"[A-Z]", pwd) and
                re.search(r"\d", pwd) and
                re.search(r"[^A-Za-z0-9]", pwd))

    def register_user(self, username, password):
        if not self._strong(password):
            raise ValueError("Password doesn't meet requirements.")
        if username in self.users:
            raise ValueError("Username exists.")

        hashed = bcrypt.hashpw((password + self.PEPPER_VALUE).encode(), bcrypt.gensalt())
        secret = pyotp.random_base32()
        self.users[username] = {"hash": hashed, "secret": secret}
        return secret

    def authenticate(self, username, password, code):
        user = self.users.get(username)
        if not user:
            print("Login failed: User does not exist.")
            return False
        if not bcrypt.checkpw((password + self.PEPPER_VALUE).encode(), user["hash"]):
            print("Login failed: Incorrect password.")
            return False
        if not pyotp.TOTP(user["secret"]).verify(code):
            print("Login failed: Invalid TOTP code.")
            return False

        print("=Login successful!")
        return True

#Interactive
if __name__ == "__main__":
    auth = SecureAuth()

    print("User Registration")
    while True:
        username = input("Choose a username: ")
        password = input("Choose a strong password: ")

        try:
            secret = auth.register_user(username, password)
            print("\n Registration successful!")

            # Generate qrcode
            uri = pyotp.totp.TOTP(secret).provisioning_uri(name=username, issuer_name="SecureAuthSystem")
            qr = qrcode.make(uri)
            qr_filename = f"{username}_totp_qr.png"
            qr.save(qr_filename)

            print(f"Scan the QR code saved on youre device as: {qr_filename}")
            print("Or type this code into your Authenticator app:", secret)
            break
        except Exception as e:
            print("\n Registration failed:", e)
            print("Please try again.\n")

    print("\n=== Login ===")
    password_try = input("Enter password: ")
    code_try = input("Enter TOTP code from your Authenticator App: ")

    auth.authenticate(username, password_try, code_try)
