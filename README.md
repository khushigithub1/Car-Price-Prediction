# 🚗 Car Price Prediction | Machine Learning & Streamlit Deployment

##  Project Overview

This project aims to predict the selling price of used cars using Machine Learning techniques. The model analyzes vehicle characteristics such as manufacturing year, fuel type, transmission type, ownership history, and kilometers driven to estimate the market value of a car.

The project demonstrates a complete Machine Learning workflow, including data preprocessing, exploratory data analysis, feature engineering, model building, evaluation, and deployment.

---

## 🎯 Objectives

* Analyze and understand the used car dataset.
* Perform data cleaning and preprocessing.
* Conduct Exploratory Data Analysis (EDA).
* Build regression models for car price prediction.
* Compare model performance using evaluation metrics.
* Deploy the best-performing model using Streamlit.

---

## 🔄 Project Workflow

Data Collection → Data Cleaning → Exploratory Data Analysis → Feature Engineering → Data Preprocessing → Model Training → Model Evaluation → Streamlit Deployment

---

## 📊 Dataset Information

The dataset contains the following features:

| Feature       | Description                                |
| ------------- | ------------------------------------------ |
| name          | Car model name                             |
| year          | Manufacturing year                         |
| selling_price | Selling price of the car (Target Variable) |
| km_driven     | Total kilometers driven                    |
| fuel          | Fuel type                                  |
| seller_type   | Seller category                            |
| transmission  | Transmission type                          |
| owner         | Ownership history                          |

---

## 🔍 Exploratory Data Analysis

The following analyses were performed:

### Univariate Analysis

* Selling Price Distribution
* Fuel Type Distribution
* Transmission Distribution
* Ownership Distribution

### Bivariate Analysis

* Selling Price vs KM Driven
* Fuel Type vs Selling Price
* Transmission vs Selling Price
* Owner Type vs Selling Price

### Multivariate Analysis

* Correlation Analysis
* Feature Relationship Exploration

---

## ⚙️ Feature Engineering

* Created a new feature: **car_age**
* Removed unnecessary features
* Converted categorical variables using One-Hot Encoding

---

## 🤖 Models Used

### 1. Linear Regression

### 2. Random Forest Regressor

---

## 📈 Model Performance

| Model                   |        MAE |       RMSE | R² Score |
| ----------------------- | ---------: | ---------: | -------: |
| Linear Regression       | 156,932.40 | 403,138.54 |   0.4955 |
| Random Forest Regressor | 149,739.44 | 394,210.44 |   0.5176 |

## 📊 Key Findings

- Random Forest Regressor outperformed Linear Regression.
- The model achieved an R² Score of 0.5176.
- Vehicle age, ownership history, and kilometers driven were important factors influencing car prices.
- The deployed Streamlit application enables real-time price prediction.

### 🏆 Best Model

Random Forest Regressor achieved the best performance with:

* R² Score: 0.5176
* MAE: 149,739.44
* RMSE: 394,210.44

---

## 💼 Business Recommendations

* Older vehicles generally have lower resale value.
* Vehicles with lower mileage tend to command higher prices.
* First-owner vehicles often retain better resale value.
* Transmission type influences market pricing.
* Fuel type impacts customer preference and resale value.

---
## 🌐 Live Demo

[![Streamlit App](https://img.shields.io/badge/Live-Demo-brightgreen)](https://khushigithub1-car-price-prediction-app-euph6m.streamlit.app/)

🚀 [Click Here to Try the Application](https://khushigithub1-car-price-prediction-app-euph6m.streamlit.app/)
---


![](images/car_dashboard.png)

---



## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* Jupyter Notebook
* Streamlit

---

## 🚀 Future Improvements

* Hyperparameter tuning
* XGBoost Regression
* Streamlit deployment enhancements
* Real-time prediction interface
* Additional vehicle features

---

## 📚 References

* Pandas Documentation
* Scikit-learn Documentation
* Matplotlib Documentation
* Streamlit Documentation
* CarDekho Dataset

---

## 📬 Connect With Me

- LinkedIn: https://www.linkedin.com/in/akanksha-srivastava-20a43623b
- GitHub: https://github.com/khushigithub1

## 👩‍💻 Author

Akanksha Srivastava

Data Science & Machine Learning Enthusiast
