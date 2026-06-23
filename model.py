import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
df = pd.read_csv("insurance.csv")
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df.duplicated().sum())
df = df.drop_duplicates()
print(df.duplicated().sum())
df = pd.get_dummies(df,columns=["sex","smoker","region"],drop_first=True)
x = df.drop("charges",axis = 1)
y = df["charges"]
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)
lr = LinearRegression()
lr.fit(x_train,y_train)
y_pred = lr.predict(x_test)
print("R2 SCORE",r2_score(y_test,y_pred))
print("MAE",mean_absolute_error(y_test,y_pred))
print("MSE",mean_squared_error(y_test,y_pred))
plt.figure(figsize=(8,6))
plt.scatter(y_test, y_pred, alpha=0.5)
plt.xlabel("Actual Charges")
plt.ylabel("Predicted Charges")
plt.title("Actual vs Predicted Insurance Charges")
plt.grid(True)
plt.show()
age = int(input("Enter Age: "))
bmi = float(input("Enter BMI: "))
children = int(input("Enter Number of Children: "))
sex = input("Enter Gender (male/female): ")
smoker = input("Smoker? (yes/no): ")
region = input("Region (northwest/northeast/southeast/southwest): ")

new_data = pd.DataFrame({
    "age":[age],
    "bmi":[bmi],
    "children":[children],
    "sex_male":[1 if sex == "male" else 0],
    "smoker_yes":[1 if smoker == "yes" else 0 ],
    "region_northwest": [1 if region == "northwest" else 0],
    "region_southeast": [1 if region == "southeast" else 0],
    "region_southwest": [1 if region == "southwest" else 0]
   
})
prediction = lr.predict(new_data)
print(f"Predicted Insurance Charges: ₹{prediction[0]:,.2f}")