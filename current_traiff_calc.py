consumed_units=int(input("Enter the number of units consumed:"))
while consumed_units<0 or consumed_units>1000:
    print("Invalid units entered. Please enter a number between 0 and 1000.")
    consumed_units=int(input("Enter the number of units consumed:"))

rate_per_unit=[4.7,6.3,8.4,9.45,10.5]

total_bill=0
if consumed_units>800: 
    units=consumed_units-800
    total_bill=units*rate_per_unit[4]
    total_bill+= 200*rate_per_unit[3]
    total_bill+= 100*rate_per_unit[2]
    total_bill+= 100*rate_per_unit[1]
    total_bill+= 300*rate_per_unit[0]
elif consumed_units>600:
    units=consumed_units-600
    total_bill=units*rate_per_unit[3]
    total_bill+= 100*rate_per_unit[2]
    total_bill+= 100*rate_per_unit[1]
    total_bill+= 300*rate_per_unit[0]
elif consumed_units>500:
    units=consumed_units-500
    total_bill=units*rate_per_unit[2]
    total_bill+= 100*rate_per_unit[1]
    total_bill+= 300*rate_per_unit[0]
elif consumed_units>400:
    units=consumed_units-400
    total_bill=units*rate_per_unit[1]
    total_bill+= 200*rate_per_unit[0]
elif consumed_units>200:
    units=consumed_units-200
    total_bill=units*rate_per_unit[0]

print("Total bill: Rs.", total_bill)