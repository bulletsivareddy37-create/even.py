def login (func):
    def inner():
        UN = input("Enter your username :")
        PSD = input("Enter your password :")
        if UN == "siva" and PAS == "asd" :
            print("login sucessfully")
            return func()
        else:
            return "Invalid credentials"
    return inner
@login
def securefile():
    return "secretefile"
print(securefile())