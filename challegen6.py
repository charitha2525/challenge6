transactions=[]
n=int(input("enter the size of the list"))
transactions=[0]*n
for i in range(n):
    transactions[i]=int(input("enter the score"))
categories={
    "normal":[],
    "large":[],
    "high_risk":[],
    "invalid":[]
}
for i in transactions:
    if i <=0:
        categories["invalid"]=categories["invalid"]+[i]
    elif i>=1 and i<=500:
        categories["normal"]=categories["normal"]+[i]
    elif i>=501 and i<=2000:
        categories["large"]=categories["large"]+[i]
    else:
        categories["high_risk"]=categories["high_risk"]+[i]
valid_transactions = [i for i in transactions if i>0]

total_value=sum(valid_transactions)
num_transactions=len(transactions)
summary=(total_value,num_transactions)

frequent =num_transactions>5
large_spending=total_value>5000
suspicious=len(categories["high_risk"])>=3

if suspicious or (frequent and large_spending):
    risk ="High Risk"
elif frequent or large_spending:
    risk = "Moderate Risk"
else:
    risk = "Low Risk"
for key,value in categories.items():
    print(f"{key}: {value}")
print(f"total transaction value :{summary[0]}")
print(f"number of transaction :{summary[1]}")
print(risk)
