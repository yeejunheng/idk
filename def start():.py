def start():
    global minsellamt,moneygain, maxsellamt, money, fruits, multiplier, lowestfruittier, highestfruittier,fruitsellprice, amtsold, upgbasecost, upgname, upgdesc, upgcost, upgcostmulti, upglvl, upgmaxlvl
    minsellamt = 1
    maxsellamt = 3
    money = 1000
    fruits = {1: "Apple", 2: "Banana", 3: "Orange", 4: "Grape", 5: "Watermelon"}
    fruitsellprice = {1: 5, 2: 10, 3: 20, 4: 50, 5: 100}
    lowestfruittier = 1
    highestfruittier = 2
    multiplier = 1
    upgname = {1: "unlock new fruits", 2: "increased inventory", 3: "better money gain", 4: "more customers", 5: "remove unwanted fruits"}
    upgdesc = {1: "unlock new fruits to sell", 2: "increase the amount of fruits you can sell at once", 3: "increase the amount of money you can earn from selling fruits", 4: "increase the amount of customers you can sell to", 5: "remove unwanted fruits from your inventory"}
    upgbasecost = {1: 50, 2: 100, 3: 150, 4: 300, 5: 500}
    upgcost = upgbasecost 
    upgcostmulti = {1: 10, 2: 3, 3: 8, 4: 5, 5: 10}
    upglvl = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    upgmaxlvl = {1: 3, 2: 10, 3: 10, 4: 10, 5: 4}
    print("Welcome to the Fruit Selling Game!")
    print("use sell() to sell fruits to earn money and shop() to view upgrades.")
def sell():
    import random
    global money, fruits, fruitsellprice, lowestfruittier, highestfruittier, amtsold, multiplier
    amtsold = random.randint(minsellamt, maxsellamt)
    moneygain = 0
    for i in range(amtsold):
        fruittier = random.randint(lowestfruittier, highestfruittier)
        moneygain += fruitsellprice[fruittier] * multiplier
    money += moneygain
    print(f"you have earned ${moneygain}. money: ${money}")
def shop():
    print("Welcome to the shop! Here are the available upgrades:")
    print("use buy(upgrade number) to purchase an upgrade.")
    for i in range(1, 6):
        print(f"    {i}. {upgname[i]} - {upgdesc[i]} - Cost: ${upgcost[i]}")
def buy(upgrade):
    global money, upgcost, upgcostmulti, lowestfruittier, highestfruittier, multiplier, maxsellamt, upgname
    if upgrade < 1 or upgrade > 5:
        print("Invalid upgrade number. Please choose a number between 1 and 5.")
        return
    if money >= upgcost[upgrade]:
        money -= upgcost[upgrade]
        print(f"You have purchased the upgrade: {upgname[upgrade]}. Your remaining money is ${money}.")
        if upgrade == 1:
            if highestfruittier < 5:
                highestfruittier += 1
                print(f"You have unlocked a new fruit: {fruits[highestfruittier]}!")
            else:
                print("You have already unlocked all fruits.")
        elif upgrade == 2:
            maxsellamt += 1
            print(f"Your maximum sell amount has increased to {maxsellamt}.")
        elif upgrade == 3:
            multiplier += 1
            print(f"Your money gain multiplier has increased to {multiplier}.")
        elif upgrade == 4:
            minsellamt += 1
            print(f"Your minimum sell amount has increased to {minsellamt}.")
        elif upgrade == 5:
            if lowestfruittier < highestfruittier:
                lowestfruittier += 1
                print(f"You have removed the lowest fruit tier from your inventory.")
            else:
                print("You cannot remove any more fruits.")
        upgcost[upgrade] *= upgcostmulti[upgrade]
        upglvl[upgrade] += 1
        print(f"The cost of the upgrade {upgname[upgrade]} has increased to ${upgcost[upgrade]}.")
        print(f"You have levelled up the upgrade {upgname[upgrade]} to level {upglvl[upgrade]}.")
    else:
        print("You do not have enough money to purchase this upgrade.")

