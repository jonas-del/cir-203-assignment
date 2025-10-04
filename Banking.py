import numpy as np



transactions = np.array([
    [1200, 1300, 1250, 1400, 1350, 1500],  
    [1100, 1150, 1200, 1250, 1300, 1350],  
    [1500, 1600, 1550, 1650, 1700, 1750],  
    [1000, 1050, 1100, 1150, 1200, 1250],  
])

print("Transaction volumes (4x6 array):")
print(transactions)


total_per_branch = np.sum(transactions, axis=1)
print("\nTotal transactions per branch:")
print(total_per_branch)


highest_branch_index = np.argmax(total_per_branch)
print(f"\nBranch with the highest total transactions: Branch {highest_branch_index + 1}")


average_per_month = np.mean(transactions, axis=0)
print("\nAverage monthly transaction volume across all branches:")
print(average_per_month)


reshaped_transactions = transactions.reshape(3, 8)
print("\nReshaped transaction array (3x8):")
print(reshaped_transactions)
