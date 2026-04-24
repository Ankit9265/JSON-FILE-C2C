data = input("Enter any text")
u=l=d=0
for c in data:
    if c.isupper():
        u = u+1
    elif c.islower():
         l=l+1
    elif c.isdigit():
         d=d+1
print(f"Total Upper Case {u}")
print(f"Total lower Case {l}")
print(f"Total Digit Case {d}") 
