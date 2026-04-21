l = list(map(int, input("Enter elements: ").split()))

l = list(set(l))   # remove duplicates
l.sort()

print("Second largest:", l[-2])