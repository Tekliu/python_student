
shopping = {}
print("Welcome to the Shopping Cart Program!")
    
    # 修改变量名，避免覆盖内置函数 list
menu_text = """
####  1. Add item to cart
####  2. Remove item from cart
####  3. View cart
####  4. Checkout
"""

print(menu_text)
# 初始输入
choice = int(input("Enter your choice: "))

while True:
    match choice:
        case 1:
            item = input("What item would you like to add? ")
            price = float(input("What is the price of the item? "))
            shopping[item] = price
            print(f"{item} has been added to your cart.")
        
        case 2:
            item = input("What item would you like to remove? ")
            if item in shopping:
                del shopping[item]
                print(f"{item} has been removed from your cart.")
            else:
                print(f"{item} is not in your cart.")
        
        case 3:
            print("Your cart:")
            for item, price in shopping.items():
                print(f"{item}: ${price:.2f}")
        
        case 4:
            total = sum(shopping.values())
            print(f"Your total is ${total:.2f}.")
            break  # 结账后退出循环
        
        case _:
            print("Invalid choice. Please try again.")
    
    # 每次循环结束前显示菜单并获取新选择
    print(menu_text)
    choice = int(input("Enter your choice: "))