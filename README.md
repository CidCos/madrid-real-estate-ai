# 🏠 Madrid Real Estate AI: Rental Price Prediction

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-Scikit_Learn-orange)
![Streamlit](https://img.shields.io/badge/Deployment-Streamlit-red)

## 📌 Project Description
This project is an **End-to-End** Data Science solution applied to the real estate sector (PropTech). The objective is to predict the monthly rental price of a property in Madrid based on its physical characteristics and location.

🔗 **[Try the Interactive Web Application Here] (We will add the Streamlit link later)**

## 🚀 Project Phases

1. **Data Collection (Webscrapping) and Cleaning:** Dataset of properties in Madrid (670 initial records). Handling missing values, outlier removal, and feature engineering (Target Encoding for neighborhoods).
2. **Exploratory Analysis (EDA) and NLP:**
    - Analysis of price distribution and geographical variables.
    - Financial Sentiment Analysis (NLP) extracting the monetary impact of keywords in descriptions (e.g., "Luxury", "Penthouse", "Interior").
3. **Machine Learning:**
    - Model benchmarking: *Linear Regression, Random Forest, Gradient Boosting*.
    - **Winning Model:** Gradient Boosting Regressor.
    - **Fine-Tuning:** Exhaustive hyperparameter optimization using `Optuna` achieving MAE (Mean Absolute Error) of ~360€.
    - Model interpretation (Feature Importance) and prediction quality (Predicted vs Real).
4. **Deployment:** Creating a user interface with `Streamlit` to query predictions in real-time and model serialization with `joblib`.

## 📁 Repository Structure
- `data/`: Processed dataset.
- `notebooks/`: Detailed notebooks with the step-by-step process (Cleaning, EDA, Modeling).
- `models/`: `.pkl` files of the trained model and geographical encoder.
- `app.py`: Source code for the Streamlit web application.
- `requirements.txt`: Dependencies for the production environment.

## 💻 How to Run Locally
1. Clone this repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `streamlit run app.py`

## 💡 Key Business Insights

During the Exploratory Data Analysis and NLP phase, we discovered vital patterns about the Madrid real estate market:

1. **Square meters = main predictor:** Property size (`m2`) explains over 60% of price variance, far outweighing extras like elevators or swimming pools.
2. **The Hidden "Premium" (NLP):** Analyzing property descriptions, the keyword `"Luxury"` adds an average price premium of **+€1,100**, validating its strong correlation with high-end assets.
3. **The "Interior Apartment" Paradox:** Contrary to intuition, the word `"Interior"` showed a positive price impact compared to `"Exterior"`, because more expensive interior apartments concentrate in prime locations (e.g., courtyard apartments in Salamanca neighborhood).

👉 *[See the complete analysis and all charts in the EDA and Modellig report (notebooks/README.md)](notebooks/README.md)*

---
*Project created by [Iván Cid](https://www.linkedin.com/in/ivan-cid-costa/ "Data Scientist & Business Analytist") as part of a Data Science portfolio.*