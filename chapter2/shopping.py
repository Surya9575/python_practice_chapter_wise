import math
items=int(input("Enter total items"))
lis=[]

for i in range(items):
    a=int(input("Enter 1 by 1 items price"))
    lis.append(a)

total_price=sum(lis)
discount=int(input("Enter discount"))
discount_ru=(total_price/100)*discount

final_pay_price=total_price-discount_ru
print("Discount percentage : ", discount)
print("Discount price is: ",discount_ru)
print("Your final pay amount", final_pay_price)