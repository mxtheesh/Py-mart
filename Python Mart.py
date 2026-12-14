import random
import copy
def create():
    c=[2,4,6,9,11]
    while True:
        a = input("Enter your name:")
        if not a.isalpha():
            print("Name must be alphabetic.")
            if choise():
                continue
            else:
                return False
        break
    while True:
        try :
            b = input("Enter your Date of Birth (dd/mm/yyyy):")
            h=b.split('/')
            [int(i) for i in h]
            if len(h) != 3:
                print("Invalid Date of Birth")
                if choise():
                    continue
                else:
                    return False
            if int(h[2])>2008:
                print()
                print("Underage to create account")
                print()
                return False
            if int(h[0])>31 or int(h[0])<1 or int(h[1])<1 or int(h[1])>12 or int(h[2])<1900:
                print("Invalid Date of Birth")
                if choise():
                    continue
                else:
                    return False
            if int(h[1]) in c and int(h[0]) == 31 :
                print("Invalid Date of Birth")
                if choise():
                    continue
                else:
                    return False
            if h[1]== '02' or h[1] == '2':
                if int(h[0])>29:
                    print("Invalid Date of Birth")
                    if choise():
                        continue
                    else:
                        return False
        except ValueError:
            print("Invalid Date of Birth")
            if choise():
                continue
            else:
                return False
        break
    user=(a,b)
    print()
    print("Please note:")
    print("The MPIN must be a 4 digit number.")
    print("The MPIN should be non negative.")
    print("The MPIN should be a whole number.")
    print()
    accnum = random.randrange(10 ** 10, 10 ** 11 - 1)
    while accnum in accnums:                                             #accnums = [accnums]
        accnum = random.randrange(10 ** 10, 10 ** 11 - 1)
    while True:
        try:
            MPIN = input("Enter a MPIN:")
            if not MPIN.isdigit():
                print("Invalid MPIN")
                if choise():
                    continue
                else:
                    return False
            if len((MPIN)) != 4 or int(MPIN) < 0:
                print("Invalid MPIN")
                if choise():
                    continue
                else:
                    return False
            else :
                break
        except ValueError:
            print("Invalid input! Enter digits only.")
    while True:
        try:
            check=input("Enter the MPIN again:")
            if not MPIN.isdigit():
                print("Invalid MPIN")
                if choise():
                    continue
                else:
                    return False
            if len(str(check)) != 4 or int(check) < 0:
                print("Invalid MPIN")
                if choise():
                    continue
                else:
                    return False
        except ValueError:
            print("Invalid input! Enter digits only.")
            continue
        if check == MPIN:
            break
        else:
            print("MPINs are not the same")
            if choise():
                continue
            else:
                return False
    MPINS[accnum]=str(MPIN)
    accounts[user] = accnum
    accnums.append(accnum)
    balance[accnum] = 0
    transhistry[accnum] = {}
    wallets[accnum] = 0
    bills[accnum]={}
    #MPINS={accnum:MPIN}
    print()
    print("-----------------------------------------------")
    print("Name           :",a)
    print("Date of Birth  :",b)
    print("Account Number :",accounts[user])
    print("MPIN           :",MPIN)
    print("user           :",user)
    print("-----------------------------------------------")
def transhistory(accnum,amount,sign,type):
        #trnshistry  = {accnum:{1:(+ - amount,balance,type)}
        transhistry[accnum][len(transhistry[accnum])+1] = (sign*amount,balance[accnum],type)
def withdraw():
    while True:
        accnum=input("Enter your 11 digit account number:")
        if not accnum.isdigit():
            print("Invalid Account Number")
            if choise():
                continue
            else:
                return False
        if accnum.isdigit():
            accnum=int(accnum)
        if accnum in accnums:
            while True:
                MPIN=input("Enter your MPIN:")
                if not MPIN.isdigit():
                    print("Invalid MPIN")
                    if choise():
                        continue
                    else:
                        return False
                if MPINS[accnum] == MPIN:
                        obalance=balance[accnum]
                        while True:
                            amount=input("Enter the amount you want to withdraw:")
                            if not amount.isdigit():
                                print("Invalid amount")
                                if choise():
                                    continue
                                else:
                                    return False
                            else:
                                amount=int(amount)
                            break
                        while True:
                            if amount <= obalance and amount>0:
                                balance[accnum]=balance[accnum]-amount
                                sign=-1
                                type='Withdraw'
                                transhistory(accnum,amount,sign,type)
                                print()
                                print(f"Successfully withdrawn {amount} rupees from {accnum}")
                                print()
                                wallets[accnum] = wallets.get(accnum, 0) + amount
                                break
                            elif amount=="0":
                                print()
                                print("Cannot withdraw 0 rupees")
                                print()
                                return False
                            else:
                                print()
                                print("Insufficient balance")
                                print()
                                return False
                        break
                else:
                    print()
                    print("Incorrect MPIN")
                    if choise():
                        continue
                    else:
                        return False
        else:
            print("ACCOUNT NOT FOUND")
            if choise():
                continue
            else:
                return False
        break
def transfer():
    while True:
        accnum=input("Enter your 11 digit account number:")
        if not accnum.isdigit():
            print("Invalid Account Number")
            if choise():
                continue
            else:
                return False
        if accnum.isdigit():
            accnum=int(accnum)
        if accnum in accnums:                                                          #"taccnum" the acc you want to transfer the money to#                                    #"accnum" is your accnumber
            while True:                                                                #"accnums" list of all the accnums created
                    MPIN=input("Enter your MPIN:")
                    if not MPIN.isdigit():
                        print("Invalid MPIN")
                        if choise():
                            continue
                        else:
                            return False
                    if MPINS[accnum] == MPIN:
                        while True:
                            amount=input("Enter the amount you want to Transfer:")
                            if not amount.isdigit():
                                print("Invalid amount")
                                if choise():
                                    continue
                                else:
                                    return False
                            if amount.isdigit():
                                amount=int(amount)
                            if amount <= balance[accnum] and amount > 0:
                                while True:
                                    taccnum=input("Enter your 11 digit account number to transfer:")
                                    if not taccnum.isdigit():
                                        print("Invalid Account Number")
                                        if choise():
                                            continue
                                        else:
                                            return False
                                    if taccnum.isdigit():
                                        taccnum=int(taccnum)
                                    if taccnum in accnums and taccnum != accnum:
                                        #obalance=balance[taccnum]
                                        balance[taccnum]+=amount
                                        sign=1
                                        type='+Transfer'
                                        transhistory(taccnum, amount, sign,type)
                                        #obalance = balance[accnum]
                                        balance[accnum] -= amount
                                        sign = -1
                                        type='-Transfer'
                                        transhistory(accnum, amount, sign,type)
                                        print()
                                        print("Succesfully transfered",amount,"rupees","to",taccnum)
                                        print()
                                        break
                                    else:
                                        print()
                                        print("Incorrect Account Number")
                                        if choise():
                                            continue
                                        else:
                                            return False
                            else:
                                print()
                                print("Insufficient funds")
                                if choise():
                                    continue
                                else:
                                    return False
                            break
                        break
                    else:
                        print()
                        print("Incorrect MPIN")
                        if choise():
                            continue
                        else:
                            return False
        else:
            print()
            print("Account does not exist")
            if choise():
                continue
            else:
                return False
        break

def change():
    while True:
        accnum = input("Enter your 11 digit account number:")
        if not accnum.isdigit():
            print("Invalid Account Number")
            if choise():
                continue
            else:
                return False
        if accnum.isdigit():
            accnum = int(accnum)
        if int(accnum) in MPINS:
            MPIN = input("Enter your MPIN:")
            if not MPIN.isdigit():
                print("Invalid MPIN")
                if choise():
                    continue
                else:
                    return False
            if MPIN == MPINS[int(accnum)]:
                print()
                print("Please note:")
                print("The MPIN must be a 4 digit number.")
                print("The MPIN should be non negative.")
                print("The MPIN should be a whole number.")
                print()
                while True:
                        MPIN = input("Enter a MPIN:")
                        if not MPIN.isdigit():
                            print("Invalid MPIN")
                            if choise():
                                continue
                            else:
                                return False
                        if len(MPIN) != 4 or int(MPIN) < 0:
                            print("Invalid MPIN")
                            if choise():
                                continue
                            else:
                                return False
                        check = input("Enter the MPIN again:")
                        if not check.isdigit():
                            print("The MPINS are not the same")
                            if choise():
                                continue
                            else:
                                return False
                        if len(check) != 4 or int(check) < 0:
                            print("Invalid MPIN")
                            if choise():
                                continue
                            else:
                                return False
                        if check == MPIN:
                            MPINS[accnum] = str(MPIN)
                            print()
                            print("Successfully Changed MPIN")
                            print()
                            break
                        else:
                            print("MPINS are not the same")
                            print()
                            if choise():
                                continue
                            else:
                                return False
            else:
                print()
                print("Incorrect MPIN")
                print()
                if choise():
                    continue
                else:
                    return False
            break
        else:
            print("ACCOUNT NOT FOUND")
            print()
            if choise():
                continue
            else:
                return False
def balanse():
    while True:
        accnum=input("Enter your 11 digit account number:")
        if not accnum.isdigit():
            print("Invalid Account Number")
            if choise():
                continue
            else:
                return False
        if int(accnum) in MPINS:
            while True:
                MPIN = input("Enter your MPIN:")
                if not MPIN.isdigit():
                    print("Invalid MPIN")
                    if choise():
                        continue
                    else:
                        return False
                if str(MPIN) == MPINS[int(accnum)]:
                    print()
                    print("Your Balance:",balance[int(accnum)])
                    print()
                    break
                else:
                    print("Incorrect MPIN")
                    if choise():
                        continue
                    else:
                        return False
        else:
            print()
            print("Account not found")
            print()
            if choise():
                continue
            else:
                return False
        break
def deposit():
    while True:
        accnum=(input("Enter your 11 digit account number:"))
        if not accnum.isdigit():
            print("Invalid Account Number")
            if choise():
                continue
            else:
                return False
        else:
            accnum=int(accnum)
        if  accnum in accnums:
            while True:
                MPIN = input("Enter your MPIN:")
                if not MPIN.isdigit():
                    print("Invalid MPIN")
                    if choise():
                        continue
                    else:
                        return False
                if MPINS[accnum] == MPIN:
                    while True:
                        amount=input("Enter the amount you want to deposit:")
                        if not amount.isdigit():
                            print("Invalid amount")
                            if choise():
                                continue
                            else:
                                return False
                        else:
                            amount=int(amount)
                        if amount <= 0:
                            print("Invalid amount")
                            if choise():
                                continue
                            else:
                                return False
                        sign=1
                        balance[accnum]+=amount
                        type="Deposit"
                        transhistory(accnum, amount, sign,type)
                        print()
                        print("Successfully deposited",amount,"rupees to",accnum)
                        print()
                        break

                else:
                    print("Incorrect MPIN")
                    if choise():
                        continue
                    else:
                        return False
                break
        else:
            print()
            print("Account not found")
            if choise():
                continue
            else:
                return False
        break
def tranis():
    while True:
        accnum = input("Enter your 11 digit account number:")
        if not accnum.isdigit():
            print("Invalid Account Number")
            if choise():
                continue
            else:
                return False
        if accnum.isdigit():
            accnum = int(accnum)
        if accnum in accnums:
            while True:
                MPIN = input("Enter your MPIN:")
                if not MPIN.isdigit():
                    print("Invalid MPIN")
                    if choise():
                        continue
                    else:
                        return False
                if MPIN == MPINS[accnum]:
                    print("Your transaction history is:          (amount,balance)")
                    print()
                    # transhistry  = {accnum:{1:((+ - amount,balance),type)}
                    # withdraw
                    # deposit
                    # -transfer
                    if not transhistry[accnum]:
                        print("No transactions yet.")
                    for i in transhistry[accnum]:
                        if transhistry[accnum][i][2] == "-Transfer" or transhistry[accnum][i][2] == "+Transfer":
                            print(' '*20,i,transhistry[accnum][i][2],"      ",(transhistry[accnum][i][0],transhistry[accnum][i][1]))
                        if transhistry[accnum][i][2] == "Withdraw":
                            print(' '*20,i,transhistry[accnum][i][2],"       ",(transhistry[accnum][i][0], transhistry[accnum][i][1]))
                        if transhistry[accnum][i][2] == "Deposit":
                            print(' '*20,i,transhistry[accnum][i][2],"        ",(transhistry[accnum][i][0], transhistry[accnum][i][1]))
                    break
                else:
                    print("Incorrect MPIN")
                    if choise():
                        continue
                    else:
                        return False
        else:
            print()
            print("Account not found")
            if choise():
                continue
            else:
                return False
        break
def cartback(cart2):
    for i in cart2:
        if i[0] =="G":
            groceries[i]["stock"] += cart2[i]["stock"]
        if i[0] == "S":
            sports[i]["stock"] += cart2[i]["stock"]
        if i[0] == "T":
            toys[i]["stock"] += cart2[i]["stock"]
        if i[0] == "A":
            accessories[i]["stock"] += cart2[i]["stock"]
        if i[0] == "D":
            devices[i]["stock"] += cart2[i]["stock"]
    cart2.clear()
    return False, cart2
def pay(total,cart2):
    while True:
        print("-----------------------------PAYMENT-----------------------------------")
        print("                      1.Account Transfer\n                      2.Wallet Payment\n                      3.Quit")
        choice=input("Enter mode of payment:")
        if choice not in ("1",'2','3'):
            print("Invalid mode")
            if choise():
                continue
            else:
                return cartback(cart2) #return  False,cart2
        if choice == "1":
            while True:
                accnum = input("Enter your 11 digit account number:")
                if not accnum.isdigit():
                    print("Invalid Account Number")
                    if choise():
                        continue
                    else:
                        return cartback(cart2)
                if accnum.isdigit():
                    accnum = int(accnum)
                if accnum in accnums:
                    while True:
                        MPIN = input("Enter your MPIN:")
                        if not MPIN.isdigit():
                            print("Invalid MPIN")
                            if choise():
                                continue
                            else:
                                return cartback(cart2)
                        if MPINS[accnum] == MPIN:
                            while True:
                                amount = total
                                if amount <= balance[accnum]:
                                    while True:
                                        # obalance=balance[taccnum]
                                        balance[taccnum] += amount
                                        sign = 1
                                        type = '+Transfer'
                                        transhistory(taccnum, amount, sign, type)
                                        # obalance = balance[accnum]
                                        balance[accnum] -= amount
                                        sign = -1
                                        type = '-Transfer'
                                        transhistory(accnum, amount, sign, type)
                                        print()
                                        print("Succesfully transfered", amount, "rupees", "to", "PYMART")
                                        bID1=len(bills.get(accnum,""))+1
                                        if bID1<10:
                                            bID="B00"+str(bID1)
                                        if bID1<100:
                                            bID="B00"+str(bID1)
                                        bills[accnum][bID]=copy.deepcopy(cart2)
                                        print()
                                        pbill(bID,accnum)
                                        cart2.clear()
                                        print()
                                        print("Thank you for shopping!!")
                                        print()
                                        return False,cart2
                                else:
                                    print()
                                    print("Insufficient funds")
                                    choice=input("Do you want to check your wallet (y/n):")
                                    if choice == "y":
                                        if wallets[accnum]<total:
                                            print("Insufficient funds in wallet")
                                            return cartback(cart2)
                                        else:
                                            print("Sufficient Funds in wallet")
                                            while True:
                                                choice=input("Do you want to Deduct the money from you wallet (y/n):")
                                                if choice == "y" or choice == "n":
                                                    break
                                                else:
                                                    print("\nInvalid input")
                                                    if choise():
                                                        continue
                                                    else:
                                                        return cartback(cart2)
                                            if choice == "y":
                                                wallets[accnum] -= total
                                                sign=1
                                                type="+transfer"
                                                balance[taccnum] += total
                                                transhistory(taccnum, total, sign, type)
                                                bID1 = len(bills.get(accnum,"")) + 1
                                                if bID1 < 10:
                                                    bID = "B00" + str(bID1)
                                                if bID1 < 100:
                                                    bID = "B00" + str(bID1)
                                                bills[accnum][bID]=copy.deepcopy(cart2)
                                                print()
                                                pbill(bID, accnum)
                                                cart2.clear()
                                                print()
                                                print('Thank you for shopping!!')
                                                return False,cart2
                                            if choice == "n":
                                                cartback(cart2)

                                    if choise():
                                        continue
                                    else:
                                        return cartback(cart2)
                                break
                        else:
                            print()
                            print("Incorrect MPIN")
                            if choise():
                                continue
                            else:
                                return cartback(cart2)
                        break
                else:
                    print()
                    print("Account does not exist")
                    if choise():
                        continue
                    else:
                        return cartback(cart2)
                break
        elif choice == "2":
            while True:
                accnum=input("Enter your wallet Account number: ")
                if not accnum.isdigit():
                    print("Invalid Account Number\n")
                    if choise():
                        continue
                    else:
                        return cartback(cart2)
                if accnum.isdigit():
                    accnum = int(accnum)
                if accnum not in wallets:
                    print("\nWallet not found\n")
                    if choise():
                        continue
                    else:
                        return cartback(cart2)
                elif accnum in wallets and total<=wallets[accnum]:
                    wallets[accnum] -= total
                    sign = 1
                    type = "+transfer"
                    balance[taccnum] += total
                    transhistory(taccnum, total, sign, type)
                    bID1 = len(bills.get(accnum,'')) + 1
                    if bID1 < 10:
                        bID = "B00" + str(bID1)
                    if bID1 < 100:
                        bID = "B00" + str(bID1)
                    bills[accnum][bID]=copy.deepcopy(cart2)
                    print()
                    pbill(bID, accnum)
                    print()
                    print("Thank you for shopping !!")
                    print()
                    cart2.clear()
                    return False

                else:
                    print("Insufficient Funds in Wallet")
                    choice = input("Do you want to transfer money to your wallet (y/n):")
                    while choice != "y" and choice != "n":
                        print("\nInvalid input")
                        if choise():
                            choice = input("Do you want to transfer money to your wallet(y/n):")
                        else:
                            return cartback(cart2),False
                    if choice == "n":
                        return False,cartback(cart2)
                    if choice == "y":
                        print("-----------------------------------------------WALLET----------------------------------------------------")
                        wallet()
                        p()
                        print()
                        continue
def Sports():
    print()
    p()
    done={}
    print(f"{'PRODUCT ID':<15}{'PRODUCT NAME':<35}{'PRICE (INR)':>15}{'STOCK':>10}")
    p()
    for i in sports:
        print(f"{i:<15}{sports[i]["name"]:<35}{sports[i]["price"]:>15}{sports[i]["stock"]:>10}")
    while True:
        print()
        pick = input("Enter your item's Product ID with comma:")
        pick = pick.split(",")
        print(pick)
        for i in pick:
            i = i.strip()
            if i in sports:
                if i not in cartov:
                    cartov[i]=sports[i]["stock"]
                if i in cart2:
                    if sports[i]["stock"] > 0:
                        cart2[i]["stock"] = cart2[i]["stock"] + 1
                        sports[i]["stock"] -= 1
                    else:
                        if not done.setdefault(i,False):
                            print(f"{sports[i]['name']} out of stock can only provide {cartov[i]} Quantities")
                            done[i] = True
                else:
                    cart2[i] = {"name": sports[i]["name"],"price": sports[i]["price"], "stock": 1}
                    sports[i]["stock"] -= 1
                    cart2[i]["stock"] = 1
            else:
                print(f"Cloud not find {i}")
        check = input("Do you want to add more(y/n):")
        if check == "y":
            for i in done:
                if i:
                    done[i]=False
            continue
        elif check == "n":
            print("\nCART")
            print(f"{"S.No":<15}{"Product":<35}{'Price':>15}{"Quantity":>10}")
            num = 1
            total = 0
            p()
            for i in cart2:
                print(f"{num:<15}{cart2[i]["name"]:<35}{cart2[i]["price"]:>15}{cart2[i]["stock"]:>10}")
                total += cart2[i]["price"] * cart2[i]["stock"]
                num += 1
            print()
            print(f"{'':<50}{'Total:':<8}{total:>7}")
            p()
            return False
        else:
            while True:
                print("Invalid input! Enter (y/n) only.")
                check = input("Do you want to continue:")
                print()
                if check == "y":
                    break
                if check == "n":
                    print("\nCART")
                    print(f"{"S.No":<15}{"Product":<35}{'Price':>15}")
                    num = 1
                    total = 0
                    for i in cart2:
                        print(f"{num:<15}{cart2[i]["name"]:<35}{cart2[i]["price"]:>15}")
                        total += cart2[i]["price"]
                        num += 1
                    print()
                    print(f"{'':<50}{'Total:':<8}{total:>7}")
                    return False
                else:
                    continue
            continue
def Toys():
    print()
    p()
    done = {}
    print(f"{'PRODUCT ID':<15}{'PRODUCT NAME':<35}{'PRICE (INR)':>15}{'STOCK':>10}")
    p()
    for i in toys:
        print(f"{i:<15}{toys[i]["name"]:<35}{toys[i]["price"]:>15}{toys[i]["stock"]:>10}")
    while True:
        print()
        pick = input("Enter your item's Product ID with comma:")
        pick = pick.split(",")
        print(pick)
        for i in pick:
            i = i.strip()
            if i in toys:
                if i not in cartov:
                    cartov[i] = toys[i]["stock"]
                if i in cart2:
                    if toys[i]["stock"] > 0:
                        cart2[i]["stock"] = cart2[i]["stock"] + 1
                        toys[i]["stock"] -= 1
                    else:
                        if not done.setdefault(i, False):
                            print(f"{toys[i]['name']} out of stock can only provide {cartov[i]} Quantities")
                            done[i] = True
                else:
                    cart2[i] = {"name": toys[i]["name"], "price": toys[i]["price"], "stock": 1}
                    toys[i]["stock"] -= 1
                    cart2[i]["stock"] = 1
            else:
                print(f"Cloud not find {i}")
        check = input("Do you want to add more(y/n):")
        if check == "y":
            for i in done:
                if i:
                    done[i] = False
            continue
        elif check == "n":
            print("\nCART")
            print(f"{"S.No":<15}{"Product":<35}{'Price':>15}{"Quantity":>10}")
            num = 1
            total = 0
            p()
            for i in cart2:
                print(f"{num:<15}{cart2[i]["name"]:<35}{cart2[i]["price"]:>15}{cart2[i]["stock"]:>10}")
                total += cart2[i]["price"] * cart2[i]["stock"]
                num += 1
            print()
            print(f"{'':<50}{'Total:':<8}{total:>7}")
            p()
            return False
        else:
            while True:
                print("Invalid input! Enter (y/n) only.")
                check = input("Do you want to continue:")
                print()
                if check == "y":
                    break
                if check == "n":
                    print("\nCART")
                    print(f"{"S.No":<15}{"Product":<35}{'Price':>15}")
                    num = 1
                    total = 0
                    for i in cart2:
                        print(f"{num:<15}{cart2[i]["name"]:<35}{cart2[i]["price"]:>15}")
                        total += cart2[i]["price"]
                        num += 1
                    print()
                    print(f"{'':<50}{'Total:':<8}{total:>7}")
                    return False
                else:
                    continue
            continue
def Accessories():
    print()
    p()
    done = {}
    print(f"{'PRODUCT ID':<15}{'PRODUCT NAME':<35}{'PRICE (INR)':>15}{'STOCK':>10}")
    p()
    for i in accessories:
        print(f"{i:<15}{accessories[i]["name"]:<35}{accessories[i]["price"]:>15}{accessories[i]["stock"]:>10}")
    while True:
        print()
        pick = input("Enter your item's Product ID with comma:")
        pick = pick.split(",")
        print(pick)
        for i in pick:
            i = i.strip()
            if i in accessories:
                if i not in cartov:
                    cartov[i] = accessories[i]["stock"]
                if i in cart2:
                    if accessories[i]["stock"] > 0:
                        cart2[i]["stock"] = cart2[i]["stock"] + 1
                        accessories[i]["stock"] -= 1
                    else:
                        if not done.setdefault(i, False):
                            print(f"{accessories[i]['name']} out of stock can only provide {cartov[i]} Quantities")
                            done[i] = True
                else:
                    cart2[i] = {"name": accessories[i]["name"], "price": accessories[i]["price"], "stock": 1}
                    accessories[i]["stock"] -= 1
                    cart2[i]["stock"] = 1
            else:
                print(f"Cloud not find {i}")
        check = input("Do you want to add more(y/n):")
        if check == "y":
            for i in done:
                if i:
                    done[i] = False
            continue
        elif check == "n":
            print("\nCART")
            print(f"{"S.No":<15}{"Product":<35}{'Price':>15}{"Quantity":>10}")
            num = 1
            total = 0
            p()
            for i in cart2:
                print(f"{num:<15}{cart2[i]["name"]:<35}{cart2[i]["price"]:>15}{cart2[i]["stock"]:>10}")
                total += cart2[i]["price"] * cart2[i]["stock"]
                num += 1
            print()
            print(f"{'':<50}{'Total:':<8}{total:>7}")
            p()
            return False
        else:
            while True:
                print("Invalid input! Enter (y/n) only.")
                check = input("Do you want to continue:")
                print()
                if check == "y":
                    break
                if check == "n":
                    print("\nCART")
                    print(f"{"S.No":<15}{"Product":<35}{'Price':>15}")
                    num = 1
                    total = 0
                    for i in cart2:
                        print(f"{num:<15}{cart2[i]["name"]:<35}{cart2[i]["price"]:>15}")
                        total += cart2[i]["price"]
                        num += 1
                    print()
                    print(f"{'':<50}{'Total:':<8}{total:>7}")
                    return False
                else:
                    continue
            continue
def Bills():
    print()
    print("----------------------------------RECIPITS-------------------------------------")
    print()
    while True:
        accnum=input("Enter Account Number:")
        if accnum.isdigit():
            accnum = int(accnum)
        else:
            print("\nINVALID ACCOUNT NUMBER")
            if choise():
                continue
            else:
                return False
        while True:
            MPIN=input("Enter MPIN:")
            if not MPIN.isdigit():
                print("\nINVALID MPIN")
                if choise():
                    continue
                else:
                    return False
            if MPINS[accnum]==MPIN:
                break
            else:
                print("INCORRECT MPIN")
                if choise():
                    continue
                else:
                    return False
        if accnum not in bills:
            print("No bills found..")
        else:
            print()
            print("-----------------------------","BILLS","----------------------------")#48720058947
            for i in bills[accnum]:
                print(f"                            {i}")
            pick = input("Enter the bill's ID that you want to check:")
            if pick in bills[accnum]:
                pbill(pick,accnum)
                return False

def pbill(bID,accnum):
    p()
    print("                                         Bill")
    p()
    print(f"Account Number: {accnum}")
    print(f'Bill.no:{bID}')
    p()
    num=1
    total = 0
    p()
    print(f"{'PRODUCT ID':<15}{'PRODUCT NAME':<35}{'PRICE (INR)':>15}{'QUANTITY':>10}")
    p()
    for i in bills[accnum][bID]:
        print(f"{num:<15}{bills[accnum][bID][i]["name"]:<35}{bills[accnum][bID][i]["price"]:>15}{bills[accnum][bID][i]["stock"]:>10}")
        total += bills[accnum][bID][i]["price"] * bills[accnum][bID][i]["stock"]
        num += 1
    print(f"{'':<50}{'Total:':<8}{total:>7}")
    print()
    p()
    return False
def Devices():
    print()
    p()
    done = {}
    print(f"{'PRODUCT ID':<15}{'PRODUCT NAME':<35}{'PRICE (INR)':>15}{'STOCK':>10}")
    p()
    for i in devices:
        print(f"{i:<15}{devices[i]["name"]:<35}{devices[i]["price"]:>15}{devices[i]["stock"]:>10}")
    while True:
        print()
        pick = input("Enter your item's Product ID with comma:")
        pick = pick.split(",")
        print(pick)# G001,G001
        for i in pick:
            i = i.strip()
            if i in devices:
                if i not in cartov:
                    cartov[i] = devices[i]["stock"]
                if i in cart2:
                    if devices[i]["stock"] > 0:
                        cart2[i]["stock"] = cart2[i]["stock"] + 1
                        devices[i]["stock"] -= 1
                    else:
                        if not done.setdefault(i, False):
                            print(f"{devices[i]['name']} out of stock can only provide {cartov[i]} Quantities")
                            done[i] = True#done{G001:True}
                else:
                    cart2[i] = {"name": devices[i]["name"], "price": devices[i]["price"], "stock": 1}
                    devices[i]["stock"] -= 1
                    cart2[i]["stock"] = 1
            else:
                print(f"Could not find {i}")
        check = input("Do you want to add more(y/n):")
        if check == "y":
            for i in done:
                if i:
                    done[i] = False
            continue
        elif check == "n":
            print("\nCART")
            print(f"{"S.No":<15}{"Product":<35}{'Price':>15}{"Quantity":>10}")
            num = 1
            total = 0
            p()
            for i in cart2:
                print(f"{num:<15}{cart2[i]["name"]:<35}{cart2[i]["price"]:>15}{cart2[i]["stock"]:>10}")
                total += cart2[i]["price"] * cart2[i]["stock"]
                num += 1
            print()
            print(f"{'':<50}{'Total:':<8}{total:>7}")
            p()
            return False
        else:
            while True:
                print("Invalid input! Enter (y/n) only.")
                check = input("Do you want to continue:")
                print()
                if check == "y":
                    break
                if check == "n":
                    print("\nCART")
                    print(f"{"S.No":<15}{"Product":<35}{'Price':>15}")
                    num = 1
                    total = 0
                    for i in cart2:
                        print(f"{num:<15}{cart2[i]["name"]:<35}{cart2[i]["price"]:>15}")
                        total += cart2[i]["price"]
                        num += 1
                    print()
                    print(f"{'':<50}{'Total:':<8}{total:>7}")
                    return False
                else:
                    continue
            continue
def Groceries():
    print()
    p()
    done = {}
    print(f"{'PRODUCT ID':<15}{'PRODUCT NAME':<35}{'PRICE (INR)':>15}{'STOCK':>10}")
    p()
    for i in groceries:
        print(f"{i:<15}{groceries[i]["name"]:<35}{groceries[i]["price"]:>15}{groceries[i]["stock"]:>10}")
    while True:
        print()
        pick = input("Enter your item's Product ID with comma:")
        pick = pick.split(",")
        print(pick)
        for i in pick:
            i = i.strip()
            if i in groceries:
                if i not in cartov:
                    cartov[i] = groceries[i]["stock"]
                if i in cart2:
                    if groceries[i]["stock"] > 0:
                        cart2[i]["stock"] = cart2[i]["stock"] + 1
                        groceries[i]["stock"] -= 1
                    else:
                        if not done.setdefault(i, False):
                            print(f"{groceries[i]['name']} out of stock can only provide {cartov[i]} Quantities")
                            done[i] = True
                else:
                    cart2[i] = {"name": groceries[i]["name"], "price": groceries[i]["price"], "stock": 1}
                    groceries[i]["stock"] -= 1
                    cart2[i]["stock"] = 1
            else:
                print(f"Cloud not find {i}")
        check = input("Do you want to add more(y/n):")
        if check == "y":
            for i in done:
                if i:
                    done[i] = False
            continue
        elif check == "n":
            print("\nCART")
            print(f"{"S.No":<15}{"Product":<35}{'Price':>15}{"Quantity":>10}")
            num = 1
            total = 0
            p()
            for i in cart2:
                print(f"{num:<15}{cart2[i]["name"]:<35}{cart2[i]["price"]:>15}{cart2[i]["stock"]:>10}")
                total += cart2[i]["price"] * cart2[i]["stock"]
                num += 1
            print()
            print(f"{'':<50}{'Total:':<8}{total:>7}")
            p()
            return False
        else:
            while True:
                print("Invalid input! Enter (y/n) only.")
                check = input("Do you want to continue:")
                print()
                if check == "y":
                    break
                if check == "n":
                    print("\nCART")
                    print(f"{"S.No":<15}{"Product":<35}{'Price':>15}")
                    num = 1
                    total = 0
                    for i in cart2:
                        print(f"{num:<15}{cart2[i]["name"]:<35}{cart2[i]["price"]:>15}")
                        total += cart2[i]["price"]
                        num += 1
                    print()
                    print(f"{'':<50}{'Total:':<8}{total:>7}")
                    return False
                else:
                    continue
            continue
def choise():
    while True:
            choice=input("Do you want to continue? (y/n):")
            if choice == "y":
                return True
            elif choice == "n":
                return False
            else:
                print("Invalid input! Enter (y/n) only.")
                print()
                continue
def check():
    while True:
        accnum = input("Enter your Account number: ")
        if not accnum.isdigit():
            print("Invalid Account Number")
            if choise():
                continue
            else:
                return cartback(cart2)
        if accnum.isdigit():
            accnum = int(accnum)
        if accnum not in wallets:
            print("Wallet not found")
            if choise():
                continue
            else:
                return cartback(cart2)
        else:
            print(f"Your wallet:{wallets[accnum]}")
            return False
def wallet():
    while True:
        accnum = input("Enter your 11 digit account number:")
        if not accnum.isdigit():
            print("Invalid Account Number")
            if choise():
                continue
            else:
                return False
        if accnum.isdigit():
            accnum = int(accnum)
        if accnum in accnums:
            while True:
                MPIN = input("Enter your MPIN:")
                if not MPIN.isdigit():
                    print("Invalid MPIN")
                    if choise():
                        continue
                    else:
                        return False
                if MPINS[accnum] == MPIN:
                    obalance = balance[accnum]
                    while True:
                        amount = input("Enter the amount you want to add to wallet:")
                        if not amount.isdigit():
                            print("Invalid amount")
                            if choise():
                                continue
                            else:
                                return False
                        else:
                            amount = int(amount)
                        if amount <= obalance and amount > 0:
                            balance[accnum] = balance[accnum] - amount
                            sign = -1
                            type = 'Withdraw'
                            transhistory(accnum, amount, sign, type)
                            print()
                            print(f"Successfully added {amount} to wallet")
                            print()
                            wallets[accnum] = wallets.get(accnum, 0) + amount
                            break
                        else:
                            print()
                            print("Insufficient funds")
                            print()
                            return False
                else:
                    print()
                    print("Incorrect MPIN")
                    if choise():
                        continue
                    else:
                        return False
                break
        else:
            print("ACCOUNT NOT FOUND")
            if choise():
                continue
            else:
                return False
        break
def p():
    print("""---------------------------------------------------------------------------------------------------------------""")
groceries={"G001": {"name": "Aashirvaad Atta 5kg", "price": 265, "stock": 18},
    "G002": {"name": "India Gate Basmati Rice 5kg", "price": 495, "stock": 12},
    "G003": {"name": "Tata Salt 1kg", "price": 28, "stock": 45},
    "G004": {"name": "Fortune Sunflower Oil 1L", "price": 145, "stock": 24},
    "G005": {"name": "Amul Taaza Milk 1L", "price": 68, "stock": 30},
    "G006": {"name": "Amul Butter 500g", "price": 285, "stock": 14},
    "G007": {"name": "Tata Sampann Toor Dal 1kg", "price": 185, "stock": 16},
    "G008": {"name": "Bru Instant Coffee 100g", "price": 175, "stock": 11},
    "G009": {"name": "Parle-G Biscuits 800g", "price": 95, "stock": 22},
    "G010": {"name": "Maggi Noodles Pack of 6", "price": 84, "stock": 35},
    "G011": {"name": "Sugar 1kg", "price": 48, "stock": 40},
    "G012": {"name": "Red Label Tea 500g", "price": 285, "stock": 13}
           } #{(Product name,ID):{"price":value,"stock":value}}
devices={"D001": {"name": "Logitech B100 Wired Mouse", "price": 399, "stock": 15},
    "D002": {"name": "Logitech K120 Keyboard", "price": 649, "stock": 10},
    "D003": {"name": "boAt Airdopes 141", "price": 1299, "stock": 8},
    "D004": {"name": "Samsung 25W USB-C Charger", "price": 999, "stock": 12},
    "D005": {"name": "SanDisk Ultra 64GB Pendrive", "price": 499, "stock": 20},
    "D006": {"name": "TP-Link Wi-Fi USB Adapter", "price": 799, "stock": 7},
    "D007": {"name": "HP Wired Headphones", "price": 899, "stock": 9},
    "D008": {"name": "Portronics Power Bank 10000mAh", "price": 1199, "stock": 6},
    "D009": {"name": "Logitech C270 Webcam", "price": 1795, "stock": 5},
    "D010": {"name": "Dell 24-inch Monitor", "price": 8999, "stock": 4}
         }
sports={"S001": {"name": "Nivia Football", "price": 699, "stock": 14},
    "S002": {"name": "Cosco Cricket Bat", "price": 1499, "stock": 8},
    "S003": {"name": "SG Cricket Tennis Ball (Pack of 6)", "price": 240, "stock": 25},
    "S004": {"name": "Nivia Basketball", "price": 899, "stock": 10},
    "S005": {"name": "Cosco Volleyball", "price": 599, "stock": 9},
    "S006": {"name": "Yonex Badminton Racket", "price": 1299, "stock": 7},
    "S007": {"name": "Badminton Shuttlecock (Pack of 6)", "price": 350, "stock": 18},
    "S008": {"name": "Skipping Rope", "price": 199, "stock": 20},
    "S009": {"name": "Cricket Batting Gloves", "price": 799, "stock": 6},
    "S010": {"name": "Football Shin Guards", "price": 299, "stock": 16}
        }
toys={"T001": {"name": "LEGO Classic Small Creative Box", "price": 899, "stock": 7},
    "T002": {"name": "Hot Wheels Single Car", "price": 179, "stock": 30},
    "T003": {"name": "Remote Control Racing Car", "price": 1299, "stock": 6},
    "T004": {"name": "Wooden Building Blocks", "price": 599, "stock": 10},
    "T005": {"name": "Rubik's Cube 3x3", "price": 249, "stock": 15},
    "T006": {"name": "Plush Teddy Bear", "price": 499, "stock": 12},
    "T007": {"name": "Jigsaw Puzzle 500 Pieces", "price": 399, "stock": 8},
    "T008": {"name": "Toy Train Set", "price": 999, "stock": 5},
    "T009": {"name": "Drawing and Colouring Kit", "price": 349, "stock": 14},
    "T010": {"name": "Mini Basketball Hoop", "price": 699, "stock": 6}
     }
accessories={"A001": {"name": "Wildcraft Laptop Backpack", "price": 1499, "stock": 9},
    "A002": {"name": "Skybags Casual Backpack", "price": 1199, "stock": 11},
    "A003": {"name": "Fastrack Analog Watch", "price": 1795, "stock": 5},
    "A004": {"name": "Parker Vector Pen", "price": 150, "stock": 25},
    "A005": {"name": "Classmate Notebook 6-Pack", "price": 240, "stock": 30},
    "A006": {"name": "Wild Stone Deodorant", "price": 199, "stock": 18},
    "A007": {"name": "Borosil Water Bottle 1L", "price": 399, "stock": 12},
    "A008": {"name": "American Tourister Wallet", "price": 599, "stock": 8},
    "A009": {"name": "Casio Digital Watch", "price": 1295, "stock": 6},
    "A010": {"name": "Noise Smartwatch Strap", "price": 299, "stock": 14}
             }
cart={"id:price":{}}
cart2={}
cartov={}
accounts = {("PYMART","1/1/1900"):17254036394,("Matheesh","11/8/2001"):48720058947}
MPINS = {17254036394:"6767",48720058947:"1234"}
transhistry = {17254036394:{},48720058947:{1: (1000000,1000000, 'Deposit')}}
balance = {17254036394:0,48720058947:1000000}                      # {accnum:balance} balance[accnum]+amount
accnums = [17254036394,48720058947]
wallets={48720058947:0}
taccnum=17254036394
ch=("12345678")
bills={48720058947:{}}
def buy():

    while True:
        print("\n\n\n-------------------------------------------CATEGORIES------------------------------------------------------------")
        print("""                                1.Groceries
                                2.Devices
                                3.Sports
                                4.Toys
                                5.Accessories
                                6.Check Cart
                                7.Finish shopping""")
        choice=input("             Enter your choice:")
        if not choice.isdigit():
            print("Invalid input\n")
            if choise():
                continue
            else:
                break
        if choice=='1':
            Groceries()
        if choice=='2':
            Devices()
        if choice=='3':
            Sports()
        if choice=='4':
            Toys()
        if choice=='5':
            Accessories()
        if choice=='6':
            total=0
            print("\nCART")
            print(f"{"S.No":<15}{"Product":<35}{'Price':>15}{"Quantity":>10}")
            num = 1
            p()
            for i in cart2:
                print(f"{num:<15}{cart2[i]["name"]:<35}{cart2[i]["price"]:>15}{cart2[i]["stock"]:>10}")
                num += 1
                total += cart2[i]["price"] * cart2[i]["stock"]
            print(f"{'':<50}{'Total:':<8}{total:>7}")
            p()
            print()
            print()
            continue
        if choice=='7':
            total = 0
            print("\nCART")
            print(f"{"S.No":<15}{"Product":<35}{'Price':>15}{"Quantity":>10}")
            num = 1
            p()
            for i in cart2:
                print(f"{num:<15}{cart2[i]["name"]:<35}{cart2[i]["price"]:>15}{cart2[i]["stock"]:>10}")
                num += 1
                total += cart2[i]["price"] * cart2[i]["stock"]
            print(f"{'':<50}{'Total:':<8}{total:>7}")
            p()
            print()
            print()
            while True:
                choice=input("Do you want to proceed with the transaction?(y/n):")
                if not choice in ["y","n"]:
                    print("Invalid input\n")
                    if choise():
                        continue
                    else:
                        return cartback(cart2)
                if choice=="y":
                    break
                if choice=="n":
                    return cartback(cart2)
            pay(total,cart2) #G001,G001
            return False
while True:
    print("\n"*1)
    print("-------------------------------------------WELCOME TO PYTHON MART------------------------------------------------")
    print("""                                1.BUY
                                2.BANK
                                3.WALLET
                                4.BILLS
                                5.EXIT""")
    #print(f"wallets:{wallets}")
    choice=input(("             Enter your choice:"))
    p()
    if choice not in ["1","2","3",'4','5']:
        print("Invalid input\n")
        if choise():
            continue
        else:
            for i in cart2:
                if i[0] == "G":
                    groceries[i]["stock"] += cart2[i]["stock"]
                if i[0] == "S":
                    sports[i]["stock"] += cart2[i]["stock"]
                if i[0] == "T":
                    toys[i]["stock"] += cart2[i]["stock"]
                if i[0] == "A":
                    accessories[i]["stock"] += cart2[i]["stock"]
                if i[0] == "D":
                    devices[i]["stock"] += cart2[i]["stock"]
            cart2.clear()
            break
    elif choice=="4":
        Bills()
    elif choice=='5':
        print("Come back again!!!!")
        break
    elif choice=="3":
        while True:
            print("-----------------------------------------------WALLET----------------------------------------------------")
            print()
            print("""                                1.Check Wallet\n                                2.Add money\n                                3.Exit""")
            choice = input("              Enter your choice:")
            if choice=="2":
                wallet()
            elif choice=="1":
                check()
            elif choice=="3":
                break
            else:
                print("Invalid input\n")
                if choise():
                    continue
                else:
                    for i in cart2:
                        if i[0] == "G":
                            groceries[i]["stock"] += cart2[i]["stock"]
                        if i[0] == "S":
                            sports[i]["stock"] += cart2[i]["stock"]
                        if i[0] == "T":
                            toys[i]["stock"] += cart2[i]["stock"]
                        if i[0] == "A":
                            accessories[i]["stock"] += cart2[i]["stock"]
                        if i[0] == "D":
                            devices[i]["stock"] += cart2[i]["stock"]
                    cart2.clear()
                    break
    elif choice=="1":
        buy()
    elif choice=="2":
        while True:
            print("-------------------------BANKING------------------------------")
            print("\n" * 2)
            print("-------------------MENU-------------------")
            print("""                 1.Create Account
                 2.Withdraw Money
                 3.Transfer Money
                 4.Check Balance
                 5.Transaction History
                 6.Change Pin
                 7.Deposit
                 8.Exit""")
            print("\n" * 2)
            choice = input("Which process do you want to perform (1,2,3,4,5,6,7,8):")
            if not choice.isdigit() or choice not in ch:
                print("Incorrect choice")
                if choise():
                    continue
                else:
                    break
            if choice == "1":
                create()
            elif choice == "2":
                withdraw()
            elif choice == "3":
                transfer()
            elif choice == "4":
                balanse()
            elif choice == "5":
                tranis()
            elif choice == "6":
                change()
            elif choice == "7":
                deposit()
            elif choice == "8":
                break



























