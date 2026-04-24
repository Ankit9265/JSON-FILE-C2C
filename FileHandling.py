with open(r"C:\Users\ak375\OneDrive\Desktop\2Apython\sample.txt", "r") as file:
 
    data = file.readlines()
    print(data) 
    print(type(data))
# with open(r"C:\Users\ak375\OneDrive\Desktop\2Apython\sample.txt", "r+") as file:
    
#     # Read data
#     data = file.read()
#     print("Old Data:")
#     print(data)
#     print(type(data))
    
#     # Move cursor to end
#     file.seek(0, 2)
    
#     # Write new data
#     file.write("\nThis is new added line")
#     file.write("\nAniruddh")
#     data = file.read()
#     print(data)