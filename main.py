import json

class  Bank:
    database = "data.json"
    data = []# dummy data 

    @staticmethod
    def update():
        with open("data.json","w") as fs:
            fs.write(json.dumps(Bank.data))



    def CreateAccount(self):
        info={
            "name":input("Enter your name :"),
            "age": int(input("Enter your age :")),
            "phone":int(input("Enter you contact no:")),
            "email":input("Enter your email id:"),
            "pin":int(input("Enter your Pin :")),
            "accountNo": 1234,
            "balance": 0
            }
        
        if info["age"]<18 or len(str(info["pin"]))!=4:
            print("your are not able to create bank acount ")
        else:
            print("bank account  has been created succesfully... ")

            for key,value in(info.items()):
                print(f"{key}:{value}")
            Bank.data.append(info)
            Bank.update()



user=Bank()


print("press 1 for Creating new bank account")
print("press 2 for Accessing  the  details of costommer ")
print("press 3 for Updateing   the details of coustumer ")
print("press 4 for Deleting any user")


choice =int(input("enter your choice"))

if choice==1:
    user.CreateAccount()
    print(user.data)



