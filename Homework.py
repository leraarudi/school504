from asyncio import Protocol

with open('C:\\Users\\Valeria\\Downloads\\Demo.log', 'r',encoding='utf-8') as file:
    ls = file.readlines()
print(ls)

s1 = "NEC"
count1 = sum(1 for item in ls if s1 in item)
s2 = "SHARP"
count2 = sum(1 for item in ls if s2 in item)
s3 = "SONY"
count3 = sum(1 for item in ls if s3 in item)

print(f"{s1}: {count1}")
print(f"{s2}: {count2}")
print(f"{s3}: {count3}")


