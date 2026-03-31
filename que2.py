total_msg=int(input("enter the total msg: "))
difference=total_msg-100
if total_msg<=100:
	print("status:Normal,Active:[total],compressed:0")
else:
	print("status:optimized,Active:100,compressed:",difference)	