from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import sklearn as sk
from sklearn.linear_model import LinearRegression

DATA = Path(__file__).parent # the folder this .py file is in
df = pd.read_csv(DATA / "apartments.csv")

print(sk.__version__)
print(pd.__version__)

print(df.head(5))
print(df.shape)

print(df['price_kr'].describe().round(0))

print(df.groupby('district')['price_kr']
      .mean()
      .round(0)
      .sort_values(ascending=False))

# We want to predict price_kr. Which column is the label (y)? 
# Name three columns you would use as features (X). 
# Is this regression or classification? Why?
# # y - price_kr
# # X - area_m2, rooms, district
# # regression - it's about numerical value (price), not a category

# For each case, say if it's supervised or unsupervised, and if supervised, regression or
# classification.
# a) Guess tomorrow's temperature - supervised, regression
# b) Sort emails into spam / not spam - supervised, classification
# c) Find groups of similar customers, without any labels - unsupervised
# d) Guess how many minutes a delivery will take - supervised, regression
# e) Decide if a photo shows a cat or a dog - supervised, classification
# f) Find unusual bank transactions without knowing which ones are fraud - unsupervised

# plt.scatter(df['area_m2'], df['price_kr'])
# plt.xlabel('Area (m2)')
# plt.ylabel('Price (SEK)')
# plt.title('Apartment Price vs. Area')
# plt.show()
# # bigger apartments cost more

X = df[['area_m2']]
y = df['price_kr']
model = LinearRegression()
model.fit(X, y)
print("Coefficient:", model.coef_) # every m2 adds ~38k
print("Intercept:", model.intercept_) # starting point for "0" m2

prediction = model.predict(
    pd.DataFrame({'area_m2': [70]})
)
print(prediction[0])
# prediction = model.predict([[70]])
# print("Predicted price:", prediction[0])

#  30, 70 and 120 m²
prediction = model.predict(
    pd.DataFrame({'area_m2': [30, 70, 120]})
)
print(prediction)
# prediction = model.predict([[30], [70], [120]])
# print("Predicted prices:", prediction)
# # predictions correspond to coefficient

X = df[['area_m2', 'distance_center_km']]
y = df['price_kr']
model2 = LinearRegression()
model2.fit(X, y)
apartments = pd.DataFrame({
    'area_m2': [70, 70],
    'distance_center_km': [1, 8]
})
predictions = model2.predict(apartments)
print("1 km:", predictions[0])
print("8 km:", predictions[1])
difference = predictions[0] - predictions[1]
print(f"Difference: {difference:,.2f} SEK")
