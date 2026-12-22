def allowed(user):
    if user == "admin":
        print("admin", user)
        return True
    return False
