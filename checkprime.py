def check_prime(num):
    for i in range(2,num):
        if num % i ==0:
            return False
        return True
n = int(input("Enter Any Number:"))
result= check_prime(n)
if result== True:
  print(f"{n}is a prime")
else:
    print(f"{n}is not prime")
        
