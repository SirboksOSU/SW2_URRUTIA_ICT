from pyscript import display
# Restaurant Order System using Python Data Types

# String data type
restaurant_name = "The Shack"
owner_name = "Lucas Urrutia"

# Integer data type
year_since = 2025

# Float data type
tax_rate = 0.08  # 8% tax

# Boolean data type
has_delivery = True
is_dine_in = True
is_takeaway = False

# List data type
product_names = ["Triple Patty Bacon Burger", "Unli Wings", "Extremely Loaded Fries"]
beverages = ["Unli Ice Tea", "Sparkling Water"]

# Tuple data type
business_hours = ("11:00 AM", "10:00 PM")

# Dictionary data type
menu = {
    "Triple Patty Bacon Burger": 349.99,
    "Unli Wings": 400.00,
    "Extremely Loaded Fries": 200.00,
    "Unli Ice Tea": 80.00,
    "Sparkling Water": 1.00
}

# Set data type
common_allergens = {"Gluten", "dairy"}

# Displaying restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")

# Display menu items
display(product_names[0], target="prod1")
display(f"₱{menu['Triple Patty Bacon Burger']:.2f}", target="price1")
display(product_names[1], target="prod2")
display(f"₱{menu['Unli Wings']:.2f}", target="price2")
display(product_names[2], target="prod3")
display(f"₱{menu['Extremely Loaded Fries']:.2f}", target="price3")
display(beverages[0], target="prod4")
display(f"₱{menu['Unli Ice Tea']:.2f}", target="price4")
display(beverages[1], target="prod5")
display(f"₱{menu['Sparkling Water']:.2f}", target="price5")

# Display additional information
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")


# Display order type
display(f"Dine-in Available", target="orderType")
