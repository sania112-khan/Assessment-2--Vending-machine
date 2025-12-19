import pyttsx3              #Importing text-to-speech library

engine=pyttsx3.init()       #Initializing the text-to-speech engine
voices= engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)     #Setting voice [0] male voice
engine.say("Welcome to the vending machine")  # Speak the welcome message 
engine.runAndWait()

# Dictionary storing items codes, item names , prices, categories, and stock
items = {
    "AA": {"name": "Pepsi", "price": 2.5, "category": "Cold Drinks", "stock": 8},
    "AB": {"name": "Mountain Dew", "price": 2.5, "category": "Cold Drinks", "stock": 8},
    "AC": {"name": "Water", "price": 1.5, "category": "Cold Drinks", "stock": 10},
    "AD": {"name": "Cold Coffee", "price": 7, "category": "Cold Drinks", "stock": 8},

    "BA": {"name": "Galaxy Chocolate", "price": 3, "category": "Snacks", "stock": 7},
    "BB": {"name": "Dairy Milk", "price": 3, "category": "Snacks", "stock": 7},
    "BC": {"name": "Salad Chips", "price": 2, "category": "Snacks", "stock": 10},
    "BD": {"name": "Lays Chips", "price": 2.5, "category": "Snacks", "stock": 10},
    "BE": {"name": "Hazelnut Croissant", "price": 3, "category": "Snacks", "stock": 5},
    "BF": {"name": "Chocolate Chip Cookies", "price": 4, "category": "Snacks", "stock": 5},
    "BG": {"name": "Spicy Nuts", "price": 1.5, "category": "Snacks", "stock": 10}
}

#Dictionary for suggesting another items after purchase     
suggestions = {
    "Mountain Dew": "Salad Chips",
    "Cold Coffee": "Hazelnut Croissant",
    "Spicy Nuts": "Water",
    "Dairy Milk": "Cold Coffee",
    "Pepsi": "Lays Chips"
}

#Fucntion to display the vening machine menu 
def display_menu():
    print("\n==Vending Machine Menu==")
    print("Note: Only available items are shown. ")
    
    categories={}           #Dicitionary to group items by category 
    
    for code, item_data in items.items():
        #Hide items that are out of stock 
        if item_data ["stock"]==0:
            continue
        
        category= item_data["category"] 
        if category not in categories:
            categories[category]=[]
        categories[category].append((code, item_data))
        
    #Displaying items category-wise
    for category, item_list in categories.items():
        print(f"\n---{category}---")
        for code, item_data in item_list:
            stock_message= "OUT OF STOCK" if item_data["stock"]==0 else f"Stock:{item_data['stock']}"
            print(f"{code}-{item_data['name']}({item_data['price']} DHS)- {stock_message}")
            
#Function to handle item purchase     
def purchase_item():
    while True:
        display_menu()   #shows the menu everytime the user wants to buy  
        
        #take the user input
        choice=input("\nEnter the item code you want to buy: ").upper()
        if choice not in items:       #Validates item code
         print("Invalid code! Please try again.")
         continue
     
        item=items[choice]
        
     #checking stock availability
        if item["stock"] <=0:
         print("Sorry,This item is out of stock")
         continue
     
        print(f"\nYou selected {item['name']} which costs {item['price']} DHS.")
        
    #Takes money input from the user
        try:
            money=float(input("Enter the amount of money: "))
            if money <=0:
               print("Please enter a positive amount. ")
               continue
        except ValueError:
            print("Invalid input! Please enter numbers only. ")
            continue
        
     # Checks if enough money is inserted   
        if money<item["price"]:
          print("Not enough money, TRANSCATION CANCELLED!!! ")
          continue
      
     # Calculating change
        change=round(money-item["price"],1)
        
     # Dispensing the item     
        print(f"\nDispensing {item['name']}...")
        print(f"Your change:{change} DHS")
        
     # Reduce the stock after purchase
        item["stock"] = item["stock"] - 1
        
     # Shows suggestions if available with the item purchased    
        if item["name"] in suggestions:
             print(f"Suggestion: Try {suggestions[item['name']]} next time!")
     # Asks user if they want to continue shopping
        continue_shopping=input("\nWould you like to buy another item? (yes/no): ").lower()
        if continue_shopping != "yes":
            print("\nThank you for using the vending machine!")
            break        
# Starts the vending machine program 
purchase_item()

