**algorithm**


The program takes a list of transaction amounts as input and stores them in a list.
Each transaction is analyzed using conditional statements and categorized into normal, large, high-risk, or invalid using a dictionary.
List comprehension is used to filter valid transactions and calculate the total amount spent. 
The program then checks for specific patterns such as frequent transactions, high total spending, and multiple high-risk transactions.
Based on these conditions, a final risk level is assigned. 
The result is displayed along with categorized data and summary details.
**
logic decision**

The main logic decision I made was combining multiple conditions instead of relying on a single factor to determine risk.
I decided that having several high-risk transactions or a combination of frequent transactions and large spending should result in a high-risk classification.
This makes the system more realistic because unusual behavior often appears as patterns rather than isolated events.
I also ensured that moderate risk is assigned when only one condition is satisfied, which helps in early detection without overestimating risk.
