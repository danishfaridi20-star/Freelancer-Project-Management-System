import secrets

def set_token(self):
        self.token=secrets.token_hex(32)
        