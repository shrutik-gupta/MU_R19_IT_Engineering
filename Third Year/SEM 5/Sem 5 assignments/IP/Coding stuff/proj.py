import pandas as pd
import mysql.connector as sql
import warnings

# Suppress the specific UserWarning from pandas
warnings.filterwarnings("ignore", category=UserWarning, module='pandas')

# Establish a connection to the MySQL database
conn = sql.connect(
    host='localhost',
    user='root',
    password='123456',
    database='airline'
)
if conn.is_connected():
    print("Connection established successfully")

def menu():
    print("** FLIGHT MANAGEMENT SYSTEM **".center(50))
    print("*******")
    print("1. Add New Passenger Detail")
    print("2. Add New Class Type Detail")
    print("3. Add Food Item Detail")
    print("4. Show Food Menu")
    print("5. Search by Food Item Name")
    print("6. Revise Rates of Food Items")
    print("7. Add New Charges for Extra Luggage")
    print("8. Show All Types of Seats and Their Ticket Prices")
    print("9. Show Type of Seats Passenger has Chosen and Their Ticket Price")
    print("10. Generate Bill for Extra Luggage")
    print("*******")

def add_passenger():
    cl = conn.cursor()
    L = []
    name = input("Enter Name: ")
    L.append(name)
    address = input("Enter Address: ")
    L.append(address)
    mobile = input("Enter Mobile: ")
    L.append(mobile)
    journeydate = input("Enter Journey Date (YYYY-MM-DD): ")
    L.append(journeydate)
    fromwhere = input("Enter Source: ")
    L.append(fromwhere)
    towhere = input("Enter Destination: ")
    L.append(towhere)

    sql_query = "INSERT INTO passenger (name, address, mobile, journeydate, fromwhere, towhere) VALUES (%s, %s, %s, %s, %s, %s)"
    cl.execute(sql_query, tuple(L))
    conn.commit()
    print("Passenger record inserted")

def add_classtype():
    cl = conn.cursor()
    df = pd.read_sql("SELECT * FROM classtype", conn)
    print(df)
    L = []
    sno = input("Enter Serial No.: ")
    L.append(sno)
    name = input("Enter Class Type Name: ")
    L.append(name)
    rate = input("Enter Rate per Ticket: ")
    L.append(rate)

    sql_query = "INSERT INTO classtype (sno, classtype, rate) VALUES (%s, %s, %s)"
    cl.execute(sql_query, tuple(L))
    conn.commit()
    print("Class type record inserted")

def add_food():
    cl = conn.cursor()
    df = pd.read_sql("SELECT * FROM food", conn)
    print(df)
    L = []
    sno = input("Enter Serial No.: ")
    L.append(sno)
    itemname = input("Enter Food Item Name: ")
    L.append(itemname)
    rate = input("Enter Rate per Food Item: ")
    L.append(rate)

    sql_query = "INSERT INTO food (sno, itemname, rate) VALUES (%s, %s, %s)"
    cl.execute(sql_query, tuple(L))
    conn.commit()
    print("Food item record inserted")

def show_food_menu():
    print("ALL AVAILABLE FOOD ITEMS")
    df = pd.read_sql("SELECT * FROM food", conn)
    print(df)

def search_by_food_item():
    print("ALL AVAILABLE FOOD ITEMS")
    df = pd.read_sql("SELECT * FROM food", conn)
    print(df)
    item_no = input("Enter Food Item No. to search: ")
    qry = f"SELECT * FROM food WHERE sno = {item_no}"
    df = pd.read_sql(qry, conn)
    print(df)

def revise_food_rate():
    print("BEFORE ANY CHANGES IN FOOD MENU")
    df = pd.read_sql("SELECT * FROM food", conn)
    print(df)
    
    cl = conn.cursor()
    cl.execute("UPDATE food SET rate = rate + 10 WHERE itemname = 'coffee'")
    conn.commit()
    
    print("AFTER REVISING FOOD RATES")
    df = pd.read_sql("SELECT * FROM food", conn)
    print(df)

def add_luggage():
    cl = conn.cursor()
    df = pd.read_sql("SELECT * FROM luggage", conn)
    print(df)
    L = []
    sno = input("Enter Serial No.: ")
    L.append(sno)
    weight = input("Enter Weight of Luggage: ")
    L.append(weight)
    rate = input("Enter Rate per Luggage: ")
    L.append(rate)

    sql_query = "INSERT INTO luggage (sno, weight, rate) VALUES (%s, %s, %s)"
    cl.execute(sql_query, tuple(L))
    conn.commit()
    print("Luggage record inserted")

def show_ticket_price():
    print("ALL AVAILABLE SEAT TYPES AND PRICES")
    df = pd.read_sql("SELECT * FROM classtype", conn)
    print(df)

def ticket_reservation():
    print("WE HAVE FOLLOWING SEAT TYPES:")
    print("1. FIRST CLASS - Rs. 20000 per PERSON")
    print("2. BUSINESS CLASS - Rs. 15000 per PERSON")
    print("3. PREMIUM ECONOMY CLASS - Rs. 10000 per PERSON")
    print("4. ECONOMY CLASS - Rs. 5000 per PERSON")
    
    choice = int(input("Enter your choice of ticket: "))
    quantity = int(input("How many tickets do you need? "))
    
    if choice == 1:
        print("You Have Chosen First Class")
        total = 20000 * quantity
    elif choice == 2:
        print("You Have Chosen Business Class")
        total = 15000 * quantity
    elif choice == 3:
        print("You Have Chosen Premium Economy Class")
        total = 10000 * quantity
    elif choice == 4:
        print("You Have Chosen Economy Class")
        total = 5000 * quantity
    else:
        print("Invalid Choice")
        return
    
    print(f"Your Total Ticket Price is: Rs. {total}")

def luggage_bill():
    weight = int(input("Enter the extra luggage weight: "))
    
    if weight == 20:
        cost = 2000
    elif weight == 25:
        cost = 500
    elif weight == 30:
        cost = 1000
    elif weight == 35:
        cost = 1500
    elif weight == 40:
        cost = 4000
    else:
        print("Invalid weight")
        return
    
    print(f"Your Extra Luggage Bill is: Rs. {cost}")

def food_bill():
    df = pd.read_sql("SELECT * FROM food", conn)
    print(df)
    
    item_no = int(input("Order Your Item No.: "))
    quantity = int(input("Enter Quantity: "))
    
    if item_no == 1:
        total = 20 * quantity
    elif item_no == 2:
        total = 40 * quantity
    elif item_no == 3:
        total = 60 * quantity
    elif item_no == 4:
        total = 100 * quantity
    elif item_no == 5:
        total = 150 * quantity
    else:
        print("Invalid Option")
        return
    
    print(f"Total Food Bill: Rs. {total}")

# Main menu loop
while True:
    menu()
    option = int(input("Enter your choice: "))
    
    if option == 1:
        add_passenger()
    elif option == 2:
        add_classtype()
    elif option == 3:
        add_food()
    elif option == 4:
        show_food_menu()
    elif option == 5:
        search_by_food_item()
    elif option == 6:
        revise_food_rate()
    elif option == 7:
        add_luggage()
    elif option == 8:
        show_ticket_price()
    elif option == 9:
        ticket_reservation()
    elif option == 10:
        luggage_bill()
    else:
        print("Invalid Option")
