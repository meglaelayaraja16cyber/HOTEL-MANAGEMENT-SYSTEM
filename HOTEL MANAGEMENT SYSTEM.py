import mysql.connector

# ==========================
# GLOBAL VARIABLES
# ==========================
myConnection = None
mysql_user = ""
mysql_pass = ""
current_cid = ""   # stores selected customer ID

roomrent = 0
restaurentbill = 0
gamingbill = 0
fashionbill = 0


# ==========================
# MYSQL CONNECTION CHECK
# ==========================
def MYSQLconnectionCheck():
    global myConnection, mysql_user, mysql_pass

    mysql_user = input("\nENTER MYSQL SERVER USERNAME: ")
    mysql_pass = input("ENTER MYSQL SERVER PASSWORD: ")

    try:
        myConnection = mysql.connector.connect(
            host="localhost",
            user=mysql_user,
            password=mysql_pass,
            auth_plugin='mysql_native_password'
        )

        print("\nCONNECTION SUCCESSFUL!")

        cursor = myConnection.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS HMS")
        cursor.execute("COMMIT")
        cursor.close()

        return True

    except Exception as e:
        print("\nERROR: CHECK USERNAME OR PASSWORD!")
        print(e)
        return False


# ==========================
# CONNECT TO HMS DATABASE
# ==========================
def MYSQLconnection():
    global myConnection

    try:
        myConnection = mysql.connector.connect(
            host="localhost",
            user=mysql_user,
            password=mysql_pass,
            database="HMS",
            auth_plugin='mysql_native_password'
        )
        return True

    except:
        print("\nERROR CONNECTING TO HMS DATABASE!")
        return False


# ==========================
# SELECT CUSTOMER (only once)
# ==========================
def selectCustomer():
    global current_cid

    current_cid = input("ENTER CUSTOMER ID: ")

    cursor = myConnection.cursor()
    cursor.execute("SELECT * FROM C_DETAILS WHERE CID=%s", (current_cid,))
    data = cursor.fetchall()
    cursor.close()

    if data:
        print("\nCustomer Found:", data)
        return True

    print("\nCustomer Not Found!")
    current_cid = ""
    return False


# ==========================
# ENTER CUSTOMER DETAILS
# ==========================
def userEntry():
    MYSQLconnection()
    cursor = myConnection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS C_DETAILS(
            CID VARCHAR(20) PRIMARY KEY,
            C_NAME VARCHAR(30),
            C_ADDRESS VARCHAR(30),
            C_AGE VARCHAR(10),
            C_COUNTRY VARCHAR(30),
            P_NO VARCHAR(20),
            C_EMAIL VARCHAR(30)
        )
    """)

    cid = input("Enter Customer ID: ")
    name = input("Enter Customer Name: ")
    address = input("Enter Address: ")
    age = input("Enter Age: ")
    country = input("Enter Country: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    cursor.execute("INSERT INTO C_DETAILS VALUES (%s,%s,%s,%s,%s,%s,%s)",
                   (cid, name, address, age, country, phone, email))

    myConnection.commit()
    print("\nCustomer Added Successfully!\n")
    cursor.close()


# ==========================
# BOOKING RECORD
# ==========================
def bookingRecord():
    if not selectCustomer():
        return

    cursor = myConnection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS BOOKING_RECORD(
            CID VARCHAR(20),
            CHECK_IN DATE,
            CHECK_OUT DATE
        )
    """)

    checkin = input("Enter Check-In Date (YYYY-MM-DD): ")
    checkout = input("Enter Check-Out Date (YYYY-MM-DD): ")

    cursor.execute("INSERT INTO BOOKING_RECORD VALUES(%s,%s,%s)",
                   (current_cid, checkin, checkout))

    myConnection.commit()
    print("\nBooking Successfully Recorded!")
    cursor.close()


# ==========================
# ROOM RENT
# ==========================
def roomRent():
    global roomrent

    if not selectCustomer():
        return

    print("\nROOM TYPES:")
    print("1. Ultra Royal – 10000")
    print("2. Royal – 5000")
    print("3. Elite – 3500")
    print("4. Budget – 2500")

    choice = int(input("Enter Room Type: "))
    days = int(input("Enter Number of Days: "))

    rates = {1: 10000, 2: 5000, 3: 3500, 4: 2500}

    if choice not in rates:
        print("Invalid Option!")
        return

    roomrent = days * rates[choice]
    print(f"Room Rent = {roomrent} Rs.")

    cursor = myConnection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ROOM_RENT(
            CID VARCHAR(20), ROOM_CHOICE INT, NO_OF_DAYS INT, ROOMRENT INT
        )
    """)

    cursor.execute("INSERT INTO ROOM_RENT VALUES(%s,%s,%s,%s)",
                   (current_cid, choice, days, roomrent))

    myConnection.commit()
    cursor.close()


# ==========================
# RESTAURANT BILL
# ==========================
def Restaurent():
    global restaurentbill

    if not selectCustomer():
        return

    print("\nMENU:")
    print("1. Veg Combo – 300")
    print("2. Non-Veg Combo – 500")
    print("3. Mix Combo – 750")

    choice = int(input("Enter Option: "))
    qty = int(input("Enter Quantity: "))

    prices = {1: 300, 2: 500, 3: 750}

    if choice not in prices:
        print("Invalid Option!")
        return

    restaurentbill = qty * prices[choice]
    print(f"Restaurant Bill = {restaurentbill} Rs.")

    cursor = myConnection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS RESTAURENT(
            CID VARCHAR(20), CUISINE INT, QUANTITY INT, BILL INT
        )
    """)

    cursor.execute("INSERT INTO RESTAURENT VALUES(%s,%s,%s,%s)",
                   (current_cid, choice, qty, restaurentbill))

    myConnection.commit()
    cursor.close()


# ==========================
# GAMING BILL
# ==========================
def Gaming():
    global gamingbill

    if not selectCustomer():
        return

    print("\nGAMES:")
    print("1. Table Tennis – 150/hr")
    print("2. Bowling – 100/hr")
    print("3. Snooker – 250/hr")
    print("4. VR Gaming – 400/hr")
    print("5. Video Games – 300/hr")
    print("6. Swimming – 350/hr")

    game = int(input("Choose Game: "))
    hour = int(input("No. of Hours: "))

    rates = {1: 150, 2: 100, 3: 250, 4: 400, 5: 300, 6: 350}

    if game not in rates:
        print("Invalid Choice!")
        return

    gamingbill = hour * rates[game]
    print(f"Gaming Bill = {gamingbill} Rs.")

    cursor = myConnection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS GAMING(
            CID VARCHAR(20), GAME INT, HOURS INT, BILL INT
        )
    """)

    cursor.execute("INSERT INTO GAMING VALUES(%s,%s,%s,%s)",
                   (current_cid, game, hour, gamingbill))

    myConnection.commit()
    cursor.close()


# ==========================
# FASHION BILL
# ==========================
def Fashion():
    global fashionbill

    if not selectCustomer():
        return

    print("\nFASHION ITEMS:")
    print("1. Shirt – 1500")
    print("2. T-Shirt – 300")
    print("3. Jeans – 4000")
    print("4. Skirt – 400")
    print("5. Innerwear – 30")

    item = int(input("Enter Choice: "))
    qty = int(input("Enter Quantity: "))

    prices = {1: 1500, 2: 300, 3: 4000, 4: 400, 5: 30}

    if item not in prices:
        print("Invalid Choice!")
        return

    fashionbill = qty * prices[item]
    print(f"Fashion Bill = {fashionbill} Rs.")

    cursor = myConnection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS FASHION(
            CID VARCHAR(20), ITEM INT, QTY INT, BILL INT
        )
    """)

    cursor.execute("INSERT INTO FASHION VALUES(%s,%s,%s,%s)",
                   (current_cid, item, qty, fashionbill))

    myConnection.commit()
    cursor.close()


# ==========================
# TOTAL BILL
# ==========================
def totalAmount():
    total = roomrent + restaurentbill + gamingbill + fashionbill

    print("\n----- CUSTOMER BILL -----")
    print("Room Rent:", roomrent)
    print("Restaurant Bill:", restaurentbill)
    print("Gaming Bill:", gamingbill)
    print("Fashion Bill:", fashionbill)
    print("TOTAL AMOUNT:", total)


# ==========================
# MAIN PROGRAM
# ==========================
if MYSQLconnectionCheck() and MYSQLconnection():

    while True:
        print("""
1. Enter Customer Details
2. Booking Record
3. Room Rent
4. Restaurant Bill
5. Gaming Bill
6. Fashion Store Bill
7. Search Customer
8. Total Bill
9. Exit
""")

        ch = int(input("Enter Choice: "))

        if ch == 1:
            userEntry()
        elif ch == 2:
            bookingRecord()
        elif ch == 3:
            roomRent()
        elif ch == 4:
            Restaurent()
        elif ch == 5:
            Gaming()
        elif ch == 6:
            Fashion()
        elif ch == 7:
            selectCustomer()
        elif ch == 8:
            totalAmount()
        elif ch == 9:
            print("Exiting Program...")
            break
        else:
            print("Invalid Choice! Try Again.")
