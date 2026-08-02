

menu = {
    'Pizza': 80,
    'Pasta': 120,
    'Burger': 150,
    'Pakura' : 180,
    'Salad': 50,
    'Coffee': 150,
    'Coffee(Regular)': 200,
    'Black-Coffee': 180,
    'Pleter': 180,
    'Beriyani': 260,
    'Greel' : 400,
    'Sharma' : 160,
    'Faluda' : 100,
    'Juce' : 50,
    'Tea' : 30,

    'Beear' : 900,
    'AC-Black-Blue' : 850,

    'Coca-Cula(Can)' : 50,
    'Coca-Cula(Pack)' : 60,
    'Sprite(Pack)' : 60,
   
}

print("Wellcome to 'DJ Dine', in Sylhet.")

print("Pizza: Rs80\nPasta: Rs120\nBurger: Rs150\nPakura : 180\n" \
      "Salad: Rs50\nCoffee: Rs150\nCoffee(Regular): Rs200\n" \
      "Black-Coffee: Rs\n180Pleter: Rs180\nBeriyani: Rs260\n" \
      "Greel : Rs400\nSharma : Rs150\nFaluda : Rs100\nJuce : Rs50\n" \
      "Tea : Rs35\n  \nBeear : Rs900\nAC-Black-Blue : Rs850\n  \n" \
      "Coca-Cula(Can) : Rs50\nCoca-Cula(Pack) : Rs60\nSprite(Pack) : Rs60\n" \
      " ")

order_total = 0

item = input("Enter the name of item you want to order =")

if item in menu:
    order_total += menu[item]
    print(f'Your item {item} has been added to your order')

else:
    print(f"Orderd item {item} is not avaialable yet")

another_order = input("Do you want to add another item? (Yes/No)") 

while (another_order == "Yes") :
    
    item = input("Enter the name of item you want to order =")

    if item in menu:
        order_total += menu[item]
        print(f'Your item {item} has been added to your order')

        another_order = input("Do you want to add another item? (Yes/No)") 

    elif (another_order == "No"):
        print(f"Your total bill is: Rs{order_total}")

    else:
        print(f"Orderd item {item} is not avaialable yet")


print(f"Your total bill is: Rs {order_total}")




