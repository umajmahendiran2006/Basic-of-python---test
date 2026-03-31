amount=int(input("enter the amount: "))
location=str(input("enter the location(new/home): "))
time_of_transaction=input("enter the time(HH:MM): ")
failed_attempts=int(input("enter failed_attempts: "))

if failed_attempts>=3:
	print("lock")
else:
	count=[]
	if amount>50000:
		count.append(1)
	hour=int(time_of_transaction.split(":")[0])
	if 0<=hour<5:
		count.append(1)
	if location=="new" :
		count.append(1)

	if len(count)>=2:
		print("risk high")
	else:
		print("risk low")			