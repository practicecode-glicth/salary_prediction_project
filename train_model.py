import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

data = {
    "experience": [1, 2, 3, 4, 5],
    "salary": [20000, 30000, 40000, 50000, 60000]
}

df = pd.DataFrame(data)

X = df[['experience']]
y = df['salary']

model = LinearRegression()
model.fit(X, y) # trains the model using the 
# provided data. It finds the best-fitting line 
# that describes the relationship between experience and salary.

pickle.dump(model, open('model.pkl', 'wb')) 
# This line saves the trained model to a file 
# named 'model.pkl' using the pickle library. 
# The 'wb' mode stands for "write binary," which 
# is necessary for saving the model in a format 
# that can be loaded later.

print("Model trained & saved!")
# This line simply prints a message to the console indicating that the model has been successfully trained and saved.