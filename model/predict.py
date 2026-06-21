import joblib

model = joblib.load("model/sales_model.pkl")

tv = float(input("TV Advertising Budget: "))
radio = float(input("Radio Advertising Budget: "))
newspaper = float(input("Newspaper Advertising Budget: "))

prediction = model.predict([[tv, radio, newspaper]])

print("\nPredicted Sales:")
print(prediction[0])