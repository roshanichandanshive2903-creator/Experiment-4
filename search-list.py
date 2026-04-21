l = list(map(int, input("Enter elements: ").split()))

x = int(input("Enter element to search: "))

if x in l:
    print("Found")
else:
    print("Not Found")