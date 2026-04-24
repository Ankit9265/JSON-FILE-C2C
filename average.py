n = int ( input ( "How Many Number you want to enter :"))
marks =[]
for i in range(1,n+1):
    mark = float(input(f" Enter Marks {i} :"))
    marks.append(mark)
total = sum(marks)
average = (total)/(n)
print("Total marks = " , total)
print("average = " , average)



    
