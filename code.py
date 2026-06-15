def is_armstrong(num):
   temp = num
   n = len(str(num))
   armstrong_sum = 0
   while temp > 0:
       digit = temp % 10
       armstrong_sum += digit ** n
       temp //= 10
   return armstrong_sum == num
# Example usage
number = 153
if is_armstrong(number):
   print(f"{number} is an Armstrong number.")
else:
   print(f"{number} is not an Armstrong number.")