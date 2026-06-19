num=input().split()
numbers =[]
for i in num:
    numbers.append(int(i))
maximum =max(numbers)
minimum =min(numbers)
print("maximum=",maximum)
print("minimum=",minimum)