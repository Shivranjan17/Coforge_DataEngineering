from sklearn.linear_model import LinearRegression

 
X = [[2],[5],[8]]
Y = [30000,60000,90000]
model = LinearRegression()
model.fit(X,Y)
print("Coefficient: ",model.coef_[0])
print("Intercept: ",model.intercept_)
prediction = model.predict([[6]])
print("Predicted Salary: ",prediction[0])