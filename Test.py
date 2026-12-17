# Assignment 9: Canteen Food Items - store, sort, search, cheapest & costliest

canteen = {}    # name -> {"price": .., "available": ..}

n = int(input("Enter number of food items: "))
for i in range(n):
    name = input("Item name: ").strip().lower()
    price = float(input("Price (Rs.): "))
    avail = input("Available? (yes/no): ").strip().lower()
    canteen[name] = {"price": price, "available": avail == "yes"}

# ---- Sort by price (ascending) ----
print("\nFood items sorted by price (low to high):")
sorted_items = sorted(canteen.items(), key=lambda item: item[1]["price"])
for name, info in sorted_items:
    status = "Available" if info["available"] else "Not Available"
    print(f"  {name.title():<15} Rs. {info['price']:<6} {status}")

# ---- Search for an item ----
key = input("\nEnter food item to search: ").strip().lower()
if key in canteen:
    info = canteen[key]
    status = "Available" if info["available"] else "Not Available"
    print(f"{key.title()} -> Price: Rs. {info['price']}, Status: {status}")
else:
    print("Item not found in the canteen menu.")

# ---- Cheapest and most expensive ----
cheapest = min(canteen, key=lambda k: canteen[k]["price"])
costliest = max(canteen, key=lambda k: canteen[k]["price"])
print("\nCheapest item       :", cheapest.title(), "- Rs.", canteen[cheapest]["price"])
print("Most expensive item :", costliest.title(), "- Rs.", canteen[costliest]["price"])