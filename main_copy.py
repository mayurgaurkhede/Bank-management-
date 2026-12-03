import json
import string
import random



class Bank:
    database="datacopy.json"
    data=[]#Dummy data 

    with open("data.json","r") as fs :
        data = json.loads(fs.read())


    @classmethod
    def __Update(cls):
        with open(cls.database,"w" )as fs: 
            fs.write(json.dumps(cls.data))


    @classmethod
    def __generate_account(cls):
        digit= random.choices(string.digits,k=3)
        alpha= random.choices(string.ascii_letters,k=2)
        special=random.choices("~!@#$%^&*()_+",k=1)
        all = digit+alpha+special
        random.shuffle(all)
        return"".join(all)
    







    def Create_Account(self):
        info = {
            "name":input("Enter your name :"),
            "age":int(input("Enter your age :")),
            "contact":int(input("Enter contact number :")),
            "Mial":input("Enter your gmail :"),
            "pin ":int(input("Enter your pin number of 4 digit :")),
            "accountno":Bank.__generate_account(),
            "balance":0
       }
        


        if info["age"]<18 or len(str(info["pin "]))!=4:
           print("YOUR ARE NOT ELIGIBLE TO ACCSESS THE ACCOUNT\n!!! pleses check !!!\nPIN IS NOT OF 4 DIGIT !!!")
        elif info["contact"]!=10:
            print("phone number is not correct enter 10 digit number to contact you")
        else:
           print("YOUR ACCOUNT CREATED SUCCESSFULLY !!!")
    
        for key,value in(info.items()):
            print(f"{key}:{value}")
           

        Bank.data.append(info)
        Bank.__Update()


    def DepositeMoney(self):
        Account_number= input("Enter your account number :")
        pin= int(input("Enter your Pin :"))
        user =[i for i in Bank.data if i["Account_number"]== Account_number and i["pin"]==pin ]
        if user==False:
            print("user does not exsits...")
        else:
            amount=int(input("Enter amount to deposit:"))
            if amount>10000 or amount<0:
                print("Sorry the amount is too much to deposits ")
            else:
                user[0]["balance"]+= amount
                Bank.__Update()
                print("Amount deposited successfully .....")


    def withdrawl(self):
        Account_number= input("Enter your account number :")
        pin= int(input("Enter your Pin :"))
        user =[i for i in Bank.data if i["Account_number"]== Account_number and i["pin"]==pin ]
        if user==False:
                print("user does not exsits...")
        else:
                amount=int(input("Enter amount to deposit:"))
                if user[0]["balance"]< amount:
                        print("Insufficent balance ")
                else:
                        user[0]["balance"]+= amount
                        Bank.__Update()
                        print("Amount withdraw successfully .....")
        
            
    def ShowDetails(self):
        accountno = input("Enter your account number :")
        pin = int(input("Enter your pin "))

        user = []
        for i in Bank.data:
              if i["accountno"] == accountno and i["pin"]== pin:
                   user.append(i)
        print(user)

        for i in Bank.data:
            if i ["accountno"]== accountno and i["pin"] == pin :
                user.append(i)

            else:
                print("No such user exsits ...")
            for key, value in user[0].items():
                print(f"{key}:{value}")
                

    def DeleteUser(self):
            accountno = input("Enter your account number :")
            pin = int(input("Enter your pin "))
    
            user = []
            for i in Bank.data:
                if i["accountno"] == accountno and i["pin"]== pin:
                    user.append(i)
            if user==False:
                print("NO such user exists..")
            else:
                check =input("Do you really want to delete your account (Y/N)")
                print(user)
                if check =="N" or check =="n":
                     print("Bypassed")

                else:
                    Bank.data.remove(user[0])
                    print("User delete successfully ...")
                    Bank.__Update()




    def UpdateDetails(self):
        accountno = input("Enter your account number :")
        pin = int(input("Enter your pin "))

        user = []
        for i in Bank.data:
            if i["accountno"] == accountno and i["pin"]== pin:
                user.append(i)
        if user==False:
            print("NO such user exists..")

        else:
            print("you can't change your account number and balance ")

            print("Fill the Details for change or leave it empty if no change .")


            new_info={
                "name": input("enter your new name:"),
                "age": input("enter your age "),
                "email":input("enter your update email"),
                "pin":input("enter your new pin"),
                "contact":input("enter your new contact :")
            }

            if new_info["name"]=="":
                new_info["name"]== user[0]["name"]

            if new_info["age"]=="":
                new_info["age"]= user[0]["age"]

            if new_info["email"]=="":
                new_info["email"]= user[0]["email"]

            if new_info["pin"]=="":
                new_info["pin"]=user[0]["pin"]

            if new_info["contact"]=="":
                new_info["contact"]=user[0]["contact"]

            new_info["accountNo"]= user[0]["accountNo"]
            new_info["balance"]= user[0]["balance"]


            if type (new_info["age"])== str:
                new_info["age"]= int(new_info["age"])

            if type (new_info["pin"])== str:
                new_info["pin"]= int(new_info["pin"])

            if type (new_info["contact"])== str:
                new_info["contact"]= int(new_info["contact"])


            for i in new_info:
                if new_info[i]== user[0][i]:
                    continue
                else:
                    user[0][i] = new_info[i]

            Bank.__Update()
            print("Details upadate successfully ::::")
            









    

user= Bank()

print("1 Create new Bank account ")
print("2 Accessing new Bank account ")
print("3 Update  Bank account ")
print("4 Delete Bank account ")
print("5 for Updating the details of any customer ")
print("6 for deleting your account ")


choice = int(input("Enter your choice :"))

if choice==1:
    user.Create_Account()
    print(user.data)

if choice==2:
    user.DepositeMoney()

if choice==3:
    user.withdrawl()

if choice==4:
    user.ShowDetails()
     
if choice==6:
    user.DeleteUser()

if choice==5:
    user.UpdateDetails()

if choice==6:
    user.DeleteUser()

