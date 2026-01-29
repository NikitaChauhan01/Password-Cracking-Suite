def load_users():
    with open("input/usernames.txt", "r") as f:
        return [line.strip() for line in f]

def load_password_samples():
    with open("input/sample_passwords.txt", "r") as f:
        return [line.strip() for line in f]
