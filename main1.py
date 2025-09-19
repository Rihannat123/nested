units =int(input("enter the units consumed :"))

if units <= 50:
    amounts = units * 2.60
    surcharge = 25
elif units <= 100:
    amounts = (50 * 2.60) +  (units - 50) * 3.25
    surcharge = 35
elif :
    amounts = (50*2.60) + (50*3.25) + (units - 100)*5.26
    surcharge=45
else:
    amounts=(50*2.60) + (50*3.25) + (100 * 5.26) + (units - 200)*8.45
    surcharge=75
    print(f" Electricity bell={amounts+surcharge:.2f}")