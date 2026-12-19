num1=float(input("Enter the first number : "))
num2=float(input("Enter the second number : "))
chu=input("Enter r to result a to adder p to product q to quotient\n").strip().lower()
if chu == 'r':
 print("result is ",(num1-num2))
elif chu == 'a':
 print("adder is ",(num1+num2))
elif chu=="p":
 print("product is ",(num1*num2))
elif chu=="q":
 if num2==0:
  print("Error: cannot divide by zero.")
 else :
  print("quotient is ",(num1/num2))
else :
 print("Error!false character.")