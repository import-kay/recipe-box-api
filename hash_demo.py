from werkzeug.security import generate_password_hash, check_password_hash

password = "correcthorsebatterystaple"
password_hash = generate_password_hash(password)

print("Password:", password)
print("Hash:", password_hash)

print("Check correct password:", check_password_hash(password_hash, "correcthorsebatterystaple"))
print("Check wrong password:", check_password_hash(password_hash, "wrong-password"))