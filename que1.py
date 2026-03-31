credit_score=int(input("enter your credit score: "))
income=int(input("enter your income: "))
emi=int(input("enter emi: "))
employment_status=str(input("enter your employment_status: "))
employment_status.lower()
EMI=income*0.50
if credit_score<600 and income<250000 and emi>EMI and employment_status!="salaried" and employment_status!="self-employed":
	print("N/A")
elif credit_score>=600 and credit_score<=749:
	print("N/A")
else:
	print("status:Approved")
	if credit_score>750 and credit_score<=799:
		print("interest rate:8%")
	else:
		print("interest rate:7%")		