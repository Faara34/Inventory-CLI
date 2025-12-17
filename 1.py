from csv import excel

from Pract.ex2 import total



print("Welcome to ONE NET CAFE")
print()
#menu
def menu():
    print("Type AID for adding item details.","\nType DID for deleting item details.","\nType UID for updating item details.",
             "\nType VID for viewing the items table.\n(Sort according to the items category) and print the current total.",
             "\nType SID for saving the item details to the text file at any time.","\nType SDD for selecting four dealers randomly from a file.",
             "\nType VRL for displaying all the details of the randomly selected dealers. \n(Sorted according to the location.)",
            "\nType LDI for displaying the items of the given dealer.","\nType ESC to exit  program.")
menu()
print()
choice= input("Please Enter your choice: ")

import random

items=[]


#Add
def AID():
    print()
    print("----------------Enter item details-------------------")
    print("Please enter the item details")
    print()
    try:
        item_id = input("Item ID: ")
        for item in items:
            if item["code"]==item_id:
                print("Item with this code already exists.")
                return


        item = {
            "ItemID": item_id,
            "Quantity" : input("Enter the item quantity: "),
            "ItemName": input("Enter Item Name"),
            "Category":input( "Enter Item Category"),
            "Price" : float(input("Whats the price of the item")),
            "Purchased_Date" : input("Enter purchased Date")
        }
        items.append(item)
        print("Item added successfully")
    except:
        print("Error adding items")


def DID():
    print()
    print("-------------Delete Items-------------")
    q=input("Do you really want to delete this item? type yes or no")
    if q== "yes":
        itemid=input("Enter item code to delete: ")
        for item in items:
            if item["ItemID"]==itemid:
                items.remove(item)
                print("Item Deleted")
                return
    else:
        print()
        menu()

def UID():
    print()
    decision= input(print("Do you really want to update?yes or no? \n if you do, "
          "your previous details would be updated"))
    if decision=="yes":
        itemid = input("Enter item code to update: ")
        for item in items:
            if item["ItemID"]==itemid:
                item["ItemName"]=input("Enter new item name: ")
                item["Category"]=input("Enter new Item brand: ")
                item["Price"]=float(input("Enter new item price: "))
                item["Quantity"]: input("Enter the item quantity: ")
                item["Purchased_Date"]: input("Enter purchased Date")
                print("Item is updated")
                return
            else:
                print("Item not found")
    else:
        print()
        menu()


def VID():
    print()
    print("-----------------Viewing items---------------")
    sorteditems= sorted(items, key=lambda x:x["ItemID"])
    total=0
    for item in sorteditems:
        print(f"{items['ItemID']:<6} {items['ItemName']:<15} {items['Category']:<15} Rs {items['Price']:<8.2f} {items['Quantity']:<5} {items['Purchased_Date']:<15}")
        total += items['price'] * items['quantity']
    print("_"* 100)
    print(f"{'Total Inventory Value:':<50} {total:.2f}")

def SID():
    print("---------------Saving items--------------------")
    if len(items)==0
        print("No items have been added")
        print()
        Exit()
    else:
        print("Saving items details to the text file...")
        print()
        filename="Item Details.txt"
        try:
            with open(filename,"w") as file:
                for item in items:
                    file.write("-----Item Details-----\n")
                    file.write(f"Item ID:, {items['ItemID']}\n")
                    file.write(f"Item Name:, {items['ItemName']}\n")
                    file.write(f"Category:,{items['Category']}\n")
                    file.write(f"Price:,{items['Price']}\n")
                    file.write(f"Quantity:,{items['Quantity']}\n")
                    file.write(f"Purchased Date:,{items['Purchased_Date']}\n")
                print("Project details saved succesfully")
                print()
        except IOError:
            print("Unable to access file")
            print()
            Exit()

def RSI:
    try:
        with open("Item details.txt","r") as file:
            lines=file.readlines()

            items{}
            for line in lines:
                line=line.strip()
















