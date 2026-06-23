# 🏥 Insurance Charges Prediction using Linear Regression

A Machine Learning project that predicts **medical insurance charges** based on factors such as age, BMI, number of children, smoking habits, gender, and region.

This project demonstrates the complete machine learning workflow, including data preprocessing, categorical data encoding, model training, evaluation, and user-based prediction.

---

## 🚀 Project Overview

The goal of this project is to estimate a person's insurance charges using the **Linear Regression** algorithm.

The model analyzes personal and health-related factors to predict expected medical insurance costs.

---

## 🧠 Machine Learning Algorithm

### Linear Regression

Linear Regression is a supervised learning algorithm used to predict continuous numerical values.

In this project, it is used to predict insurance charges based on customer information.

---

## 🛠 Technologies Used

* Python
* Pandas
* Matplotlib
* Scikit-learn

---

## 📂 Project Structure

```bash
Insurance-Charges-Prediction/
│
├── insurance.csv
├── main.py
├── README.md
```

---

## ⚙️ Features

* Data cleaning and duplicate removal
* One-Hot Encoding for categorical variables
* Linear Regression model training
* Model evaluation using R² Score, MAE, and MSE
* Actual vs Predicted visualization
* User input-based insurance charge prediction

---

## 📊 Dataset Features

Input Features:

* Age
* Gender
* BMI
* Number of Children
* Smoker Status
* Region

Target Variable:

* Insurance Charges

---

## 🔄 Data Preprocessing

The following preprocessing steps were performed:

* Checked for missing values
* Removed duplicate records
* Applied One-Hot Encoding on:

  * Sex
  * Smoker
  * Region
* Split dataset into training and testing sets

---

## 📈 Model Evaluation

The model performance is measured using:

* R² Score
* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)

These metrics help evaluate prediction accuracy.

---

## ▶️ How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/insurance-charges-prediction.git
```

### 2. Open the Project Folder

```bash
cd insurance-charges-prediction
```

### 3. Install Required Libraries

```bash
pip install pandas matplotlib scikit-learn
```

### 4. Run the Program

```bash
python main.py
```

### 5. Enter User Details

Example:

```text
Enter Age: 25
Enter BMI: 24.5
Enter Number of Children: 1
Enter Gender (male/female): male
Smoker? (yes/no): no
Region (northwest/northeast/southeast/southwest): northwest
```

### 6. View Prediction

```text
Predicted Insurance Charges: ₹12,345.67
```

---

## 📉 Visualization

The project generates a scatter plot comparing:

* Actual Insurance Charges
* Predicted Insurance Charges

This helps visualize model performance and prediction quality.

---

## 🎓 What I Learned

Through this project, I learned:

* Data preprocessing using Pandas
* One-Hot Encoding of categorical features
* Linear Regression modeling
* Model evaluation techniques
* Data visualization with Matplotlib
* Real-world prediction workflows

---

## 📌 Future Improvements

* Feature scaling and optimization
* Compare different regression models
* Hyperparameter tuning
* Deploy using Streamlit
* Improve prediction accuracy with advanced algorithms

---

## 👨‍💻 Author

**Shubh Gudka**

Diploma Computer Engineering Student
Aspiring Machine Learning Engineer | Python Developer

---

⭐ If you found this project useful, feel free to star the repository!
