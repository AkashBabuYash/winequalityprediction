The dataset used in this project is downloaded from Kaggle.

Dataset Name: Wine Quality Dataset (WineQT.csv)

It contains various chemical properties of wine such as:

Fixed Acidity

Volatile Acidity

Citric Acid

Residual Sugar

Chlorides

Free Sulfur Dioxide

Total Sulfur Dioxide

Density

pH

Sulphates

Alcohol

Quality (Target Variable)

You can download the dataset from Kaggle and place the file WineQT.csv in the project directory before running the application.

⚙️ Technologies Used

Python

NumPy

Pandas

Scikit-learn

Streamlit

🧠 Machine Learning Models Used
1️⃣ Random Forest Classifier

Used for binary classification

Predicts whether the wine is High Quality (Quality = 7) or Not High Quality

2️⃣ Random Forest Regressor

Used for predicting the actual wine quality score

🔄 Project Workflow

Load the dataset

Check missing values

Create a binary target variable:

Quality = 7 → High Quality (1)

Others → Not High Quality (0)

Split data into training and testing sets

Train:

RandomForestClassifier

RandomForestRegressor

Evaluate classification accuracy

Take user input through Streamlit sidebar

Display prediction results

📈 Model Evaluation

The application displays:

✅ Classification Accuracy

🎯 Predicted Quality Score (Regression Output)

🚀 How to Run the Project
Step 1: Clone the Repository
git clone https://github.com/your-username/your-repository-name.git
Step 2: Install Required Libraries
pip install -r requirements.txt

Or manually install:

pip install numpy pandas scikit-learn streamlit
Step 3: Add Dataset

Download the dataset from Kaggle and place:

WineQT.csv

inside the project folder.

Step 4: Run the Application
streamlit run app.py

(Replace app.py with your Python file name if different.)

🎯 Features of the Application

Interactive user input for wine properties

Real-time prediction

Clean dataset preview

Missing value check

Dual ML models (Classification + Regression)

📌 Future Improvements

Add model performance metrics for regression (MAE, RMSE, R²)

Deploy on cloud (Streamlit Cloud / Render / Heroku)

Improve feature engineering

Add model comparison (Logistic Regression, XGBoost, etc.)


######
for running this projeft follow following steps-
1 put dataset from kaggle 
2 install all dependancy
3 run the project by streamlit run filename.py
4 success
