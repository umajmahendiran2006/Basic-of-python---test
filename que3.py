request_count=int(input("enter your request: "))
if request_count>=5:
	print("Status:blocked(Rate Limit Exceeded)")
else:
	print("allowed")	