<!-- STEP 1: Create Project Folder -->
# Create a folder → salary_prediction_project

## Create Virtual Environment (VERY IMPORTANT)

python -m venv venv

## Install Libraries
Becoz, We install libraries because Python doesn’t have these features by default.

=> pip install pandas scikit-learn flask streamlit

1. pandas → Data Handling
=> To create and manage dataset
   ex: 
    df = pd.DataFrame(data)

2. scikit-learn → Machine Learning
=> To train ML model
   ex: 
   model = LinearRegression()
   model.fit(X, y)

3. flask → API (Model Serving)
=> To connect model with users
   ex:
   @app.route('/predict')

4. streamlit → UI (Frontend)
=> To create simple web app
   ex:
   st.title("Salary App")

<!-- ------------------------------------------
 -->

## Create Files
<!-- create 3 files to separate different tasks (clean, organized, and industry standard) -->

1. train_model.py
2. app.py
3. app_ui.py

1. train_model.py → Model Creation
=> What it does:
1. Load data
2. Train model
3. Save model

2. app.py → API (Model Serving)
=> What it does:
1. Load trained model
2. Accept user input
3. Return prediction
This is: Bridge between model and real world

3. app_ui.py → Frontend (User Interface)
=> What it does:
1. Take input from user
2. Show prediction nicely

Ex:
1. Input box
2. Button
3. Output display


<!-- ------------------------ -->

## Run Model Training

CMD: python train_model.py

OP: Model trained & saved!
Ex: You’ll see model.pkl file created

## Run API

CMD: python app.py

OP: http://127.0.0.1:5000/

## Test API (Important)

CMD: Use Postman

Request:
   Method: POST
   URL: http://127.0.0.1:5000/predict

Body:
   {
   "experience": 4
   }

Response:
   {
   "salary": 50000
   }

## Run UI

CMD: streamlit run app_ui.py
EX: will open automatically

