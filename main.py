#enter the number of whole numbers
num=int(input("Enter the number of whole numbers: "))
#initialize sum variable
sum=0
#loop to get whole numbers and calculate sum
for i in range(1,num+1):
    #increase the sum
    sum=sum+i
#print the result
print(f"The sum of {num} whole numbers is: {sum}")