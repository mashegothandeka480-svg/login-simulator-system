# Simple Login Simulator System

USERNAME = "admin"
PASSWORD = "23666"


max_attempts = 3
attempts = 0

print("==== Login System ====")

while attempts < max_attempts:
    user = input("Enter username: ")
    pw = input("Enter password: ")
    
    if user == USERNAME and pw == PASSWORD:
        print("✅ Login successful! Welcome,", user)
        break
    else:
        attempts += 1
        print(f"❌ Incorrect username or password. Attempts left: {max_attempts - attempts}")
        
    if attempts == max_attempts:
        print("\n🚫 You have exceeded the maximum number of attempts. Access denied.")