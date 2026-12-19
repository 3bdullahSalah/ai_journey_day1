num1=float(input("Enter the first number : "))
num2=float(input("Enter the second number : "))
result=(num1)-(num2)
adder=(num1)+(num2)
product=(num1)*(num2)
chu=input("Enter r to result a to adder p to product q to quotient\nc")
if chu == 'r':
 print("result is ",result)
elif chu == 'a':
 print("adder is ",adder)
elif chu=="p":
 print("product is ",product)
elif chu=="q":
 if num2==0:
  print("Error: cannot divide by zero.")
 else :
  print("quotient is ",(num1)/(num2))
