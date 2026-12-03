# import json 
# import random
# import string


# class Bank:
#     database="data.json"
#     data=[]


#     try:
#         with open("data,json","r") as fs:
#             data=json.loads(fs.read())

#     except Exception as err:
#         print(f"an arror occurs as{err}")

    
#     @classmethod
#     def update(cls):
#         with open("data,json","w") as fs:
#             fs.write(json.dumps(Bank.data))


#     def __genetate_accountNo():
#         digits = random.choices(string.digits,k=3)
#         alpha = random.choices(string.ascii_letters,k=2)
#         special = random.choices("!@#$%^&*()",k=2)
#         id = digits+alpha+special
#         random.shuffle(id)
#         return "".join(id)


#     def DeleteUser(self):
#         accountNo=input("enter your account number :")
#         pin = int(input("enter your 4 digit pin :"))

#         user=[]
#         for i in Bank.data:
#             if i["accountNo."]==accountNo and i["pin"]==pin:
#                 user

#         if user==False:
#             print("no such user exists...")
#         else:
#             check=input("do you really want to delete your account (y/n)")
#             if check == "n" or check=="N":
#                 print("bypassed")

#             else:
#                 Bank.data.remove(user[0])
#                 bank.__update()
#                 print("")

#     def UpdateDetails(self):
#         accountNo=input("enter your account no. :")
#         pin=int(input("enter your pin :"))

#         user=[]
#         for i in Bank.data:
#             if i["accountNo."]==accountNo and i["pin"]==pin:
#                 user.append(i)
#         if user==False:
#             print("no such user exixts...")
#         else:
#             print("you can not update your account and balance...")
#             print("fill the details you want to update and laeve it empty if no change")
#             new_info={
#                 "name" : input("Enter your name : "),
#                 "age"  : input("Enter your age: "),
#                 "contact" : input ("Enter your contact: " ),
#                 "email" : input ("Enter your email ID: "),
#                 "pin" : input ("Enter your pin: "),
#             }

#             if new_info["name"]=="":
#                 new_info["name"]=user[0]["name"]

#             if new_info["age"]=="":
#                 new_info["age"]=user[0]["age"]
            
#             if new_info["contact"]=="" :
#                 new_info["contact"]=user[0]["contact"]

#             if new_info["pin"]=="" :
#                 new_info["pin"]=user[0]["pin"]

#             if new_info["email"]=="" :
#                 new_info["email"]=user[0]["email"]

#             new_info["accountNo."]=user[0]["accountNo."]
#             new_info["balance"]=user[0]["balance"]

#             if type(new_info["pin"])==str:
#                 new_info["pin"]=int(new_info["pin"])

#             if type(new_info["age"])==str:
#                 new_info["age"]=int(new_info["age"])

#             if type(new_info["contact"])==str:
#                 new_info["contact"]=int(new_info["contact"])



#     def CreateAccount(self):

#         info = {
#             "name" : input("Enter your name : "),
#             "age"  : int (input("Enter your age: ")),
#             "contact" : int (input ("Enter your contact: " )),
#             "email" : input ("Enter your email ID: "),
#             "pin" : int (input ("Enter your pin: ")),
#             "accountNo." : Bank.__genetate_accountNo(),
#             "balance": 0
#         }
#         if info["age"] < 18 or len(str(info["pin"])) !=4:
#             print("Bank account cannot br created...")

#         else:
#             print("Bank Account Created Sucessfully...")
#             for key,value in info.items():
#                 print(f"{key} :{value}")
#             Bank.data.append(info)
#             Bank.update()

#     def depositmoney(self):
#         accountNo = input("enter your acccount number : ")
#         pin = int(input("enter your 4 digit pin :"))
#         user_data = None
#         for i in Bank.data:
#             if i["accountNo."]==accountNo and pin == i["pin"]:
#                 user_data.append(i)
#                 break
#         else:
#             print("no such user exists....")



# print("press 1 foor creating an account")
# print("press 2 for accessing the account deatials")
# print("press 3 for updating the account")
# print("press 4 for deleting the account")
# user=Bank()

# choice=int(input("enter your choice :"))
# if choice==1:
#     user.CreateAccount()
#     print(user.data)

import json
import random 
import string

class Bank:
    database = "data.json"
    data = []
    try: 
        with open("data.json","r") as fs:
            data = json.loads(fs.read())

    except Exception as err:
        print(f"An error occured as {err}")

    @classmethod
    def __update(cls):
        with open("data.json", "w") as fs:
            fs.write(json.dumps(Bank.data))

    def __generate_accountno():
        digits = random.choices(string.digits, k=3)
        alpha = random.choices(string.ascii_letters, k=2)
        special = random.choices("!@#$%^&*()",k=2)
        id = digits + alpha + special
        random.shuffle(id)
        return "".join(id)

    def CreateAccount(self):
        info = {
            "name" : input("Enter your name: "),
            "age"  : int(input("Enter your age: ")),
            "contact" : int(input("Enter your contact: ")),
            "email" : input("Enter your email ID: "),
            "pin" : int(input("Enter your Pin: ")),
            "accountNo." : Bank.__generate_accountno(),
            "balance" : 0
        } 
        if info["age"] < 18 or len(str(info["pin"])) != 4:
            print("Bank account cannot be created...")

        else:
            print("Bank Account Created Sucessfully...")
            for key , value in info.items():
                print(f"{key} : {value}")
            Bank.data.append(info)
            Bank.__update()


    def depositeMoney(self):
        accountNo = input("Enter your account number: ")
        pin = int(input("Enter your 4 digit pin: "))

        user = []
        for i in Bank.data:
            if i["accountNo."] == accountNo and i["pin"] == pin:
                user.append(i)

        if user == False:
            print("No such user exists")

        else:
            amount = int(input("Enter amount to deposit: "))

            if amount > 10000 or amount < 0:
                print("Sorry too big amount")
            
            else:
                user[0]["balance"] += amount 
                Bank.__update()
                print("Money deposited successfully...")


    def WithdrawMoney(self):
        accountNo = input("Enter your account number: ")
        pin = int(input("Enter your 4 digit pin: "))
    
        user = []
        for i in Bank.data:
            if i["accountNo."] == accountNo and i["pin"] == pin:
                user.append(i)
    
        if user == False:
            print("No such user exists")
    
        else:
            amount = int(input("Enter amount to withdraw: "))

            if user[0]["balance"] < amount:
                print("Insufficent funds...")
                
            else:
                user[0]["balance"] -= amount 
                Bank.__update()
                print("Money withdraw successfully...")

    def ShowDetails(self):
        accountNo = input("Enter your account number: ")
        pin = int(input("Enter your 4 digit pin: "))
            
        user = []
        for i in Bank.data:
            if i["accountNo."] == accountNo and i["pin"] == pin:
                user.append(i)

        for key, value in user[0].items():
            print(f"{key} -> {value}")



    def UpdateDetails(self):
        accountno = input("Enter you account number: ")
        pin = int(input("Enter your pin: "))

        user = []

        for i in Bank.data:
            if i["accountNo."] == accountno and i["pin"] == pin:
                user.append(i)

        if user == False:
            print("No such user exists....")

        else:
            print("You cannot update account number and your balance...")

            print("Fill the details you want to update and leave it empty if no change")

            new_info = {
                "name" : input("Enter your new name: "),
                "pin" : input("Enter you new pin: "),
                "age" : input("Enter you age: "),
                "email" : input("Enter your new mail: "),
                "contact": input("Enter your new contact: ")
            }

            if new_info["name"] == "":
                new_info["name"] = user[0]["name"]

            if new_info["pin"] == "":
                new_info["pin"] = user[0]["pin"]

            if new_info["age"] == "":
                new_info["age"] = user[0]["age"]

            if new_info["email"] == "":
                new_info["email"] = user[0]["email"]

            if new_info["contact"] == "":
                new_info["contact"] = user[0]["contact"]


            new_info["accountNo."] = user[0]["accountNo."]
            new_info["balance"] = user[0]["balance"]

            if type(new_info["pin"]) == str:
                new_info["pin"] = int(new_info["pin"])

            if type(new_info["age"]) == str:
                new_info["age"] = int(new_info["age"])

            if type(new_info["contact"]) == str:
                new_info["contact"] = int(new_info["contact"])


            for i in new_info:
                if new_info[i]==user[0][i]:
                    continue
                else:
                    user[0][i]=new_info[i]

            Bank.__update()
            print("details updates sucessfully...")

        
    def DeleteUser(self):
        accountNo = input("Enter your account number: ")
        pin = int(input("Enter your 4 digit pin: "))
            
        user = []
        for i in Bank.data:
            if i["accountNo."] == accountNo and i["pin"] == pin:
                user.append(i)

        if user == False:
            print("No such user exists...")
        else:
            check = input("Do you really want to delete your account (Y/N): ")
            if check == "N" or check == "n":
                print("Bypassed")

            else:
                Bank.data.remove(user[0])
                Bank.__update()
                print("User deleted successfully")

user = Bank()
while True:
    print("Press 1 for Creating account")
    print("Press 2 for Depositing money")
    print("Press 3 for withdrawing money")
    print("Press 4 for showing details")
    print("Press 5 for updating details")
    print("Press 6 for removing records")

    choice = int(input("Enter your choice: "))

    if choice == 0:
        print("byee...")
        
        break

    if choice == 1:
        user.CreateAccount()

    if choice == 2:
        user.depositeMoney()

    if choice == 3:
        user.WithdrawMoney()

    if choice == 4:
        user.ShowDetails()

    if choice == 5:
        user.UpdateDetails()

    if choice == 6:
        user.DeleteUser()