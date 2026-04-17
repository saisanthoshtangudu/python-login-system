def login(fanc):
    def display(name):
        users = { "SAI SANTHOSH": "Sai@12345","VAMSI": "Vamsi@12345",
            "SAHU NARAYANA": "Sahu@12345"}

        name = name.upper()
        if name not in users:
            print("USER NOT FOUND")
            return
        attempts = 3
        while attempts > 0:
            pw = input("Enter your password : ")
            if pw == users[name]:
                print("WELCOME BACK AGAIN!")
                fanc(name)
                print("HAVE A NICE DAY")
                return   
            else:
                attempts -= 1
                print(f"WRONG PASSWORD, YOU HAVE ONLY {attempts} ATTEMPTS LEFT")

        print("ACCOUNT LOCKED, PLEASE CONTACT OUR CUSTOMER CARE")

    return display


@login
def show(name):
    print(f"User name : {name}")
show(input("Enter your name : "))
