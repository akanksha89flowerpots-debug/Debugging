# Problem 2

packages = int(input("Enter # of packages to ship: "))
shipping_type = input("Enter r for regular, e for express: ")

if shipping_type == "r":
    rate = 10
else:
    rate = 15

total_cost = packages * rate

print(f"Total cost: $ {total_cost}")
