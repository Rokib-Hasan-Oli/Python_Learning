import seaborn as sns

# Load the Tips dataset
age = [2, 5, 7, 13, 18, 20, 21, 30, 32, 40, 40, 40, 43, 44, 45, 45, 50, 57, 60, 70, 77, 90]
ages = sns.load_dataset("age")
sns.histplot(data=ages,x=age,bins=7,color="red")
