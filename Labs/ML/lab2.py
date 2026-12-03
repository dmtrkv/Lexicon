from pathlib import Path
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text

DATA = Path(__file__).parent
apartments = pd.read_csv(DATA / "apartments.csv").copy()
churn = pd.read_csv(DATA / "churn.csv").copy()
print(pd.__version__)

# Exercise 1
apartments = pd.get_dummies(
    apartments,
    columns=['district'],
    dtype=int
)
y = apartments['price_kr']
X = apartments.drop(columns=['price_kr'])
print(X.columns)

# Exercise 2
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
print("Train rows:", len(X_train))
print("Test rows:", len(X_test))

# Exercise 3
model = LinearRegression()
model.fit(X_train, y_train)  # 80%
# how well prediction works on `test` data (20%)
print(model.score(X_test, y_test))

# Exercise 4
print(pd.Series(model.coef_, index=X.columns).round(2))

# Exercise 5
# prediction = model.predict(
#     pd.DataFrame({'area_m2': [65],
#                   'rooms': [3],
#                   'floor': [2],
#                   'year_built': [1995],
#                   'distance_center_km': [1.8],
#                   'balcony': [1],
#                   'monthly_fee_kr': [3500],
#                   'district_Centrum': [0],
#                   'district_Eriksberg': [0],
#                   'district_Gottsunda': [0],
#                   'district_Luthagen': [1],
#                   'district_Sävja': [0],
#                   })
# )
apt = pd.DataFrame({'area_m2': [65],
                    'rooms': [3],
                    'floor': [2],
                    'year_built': [1995],
                    'distance_center_km': [1.8],
                    'balcony': [1],
                    'monthly_fee_kr': [3500],
                    'district_Centrum': [0],
                    'district_Eriksberg': [0],
                    'district_Gottsunda': [0],
                    'district_Luthagen': [1],
                    'district_Sävja': [0],
                    })
apt = apt[X.columns] # insure columns match
prediction = model.predict(apt)
print(f"{prediction[0]:.2f}")

# Exercise 6
print(churn['churned'].value_counts())

# Exercise 7
y = churn['churned']
X = churn.drop(columns=['customer_id', 'churned'])
print(X.columns)
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
print("Train rows:", len(X_train))
print("Test rows:", len(X_test))
model = LogisticRegression(max_iter=1000) # Classification!
model.fit(X_train, y_train)
print(model.score(X_test, y_test))

# Exercise 8
probabilities = model.predict_proba(X_test.iloc[:5])
predictions = model.predict(X_test.iloc[:5])
for i in range(5):
    print(
        f"Customer {i+1}: {probabilities[i]}, {predictions[i]}" # i: [stay, leave], prediction
    )

# Exercise 9
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)
print(model.score(X_test, y_test))

# Exercise 10
tree_rules = export_text(
    model,
    feature_names=list(X_train.columns)
)
print(tree_rules) 
# |--- days_since_last_order <= 185.50
# |   |--- orders_last_year <= 4.50
# |   |   |--- days_since_last_order <= 78.00
# |   |   |   |--- class: 0
# |   |   |--- days_since_last_order >  78.00
# |   |   |   |--- class: 1
# |   |--- orders_last_year >  4.50
# |   |   |--- days_since_last_order <= 97.50
# |   |   |   |--- class: 0
# |   |   |--- days_since_last_order >  97.50
# |   |   |   |--- class: 0
# |--- days_since_last_order >  185.50
# |   |--- days_since_last_order <= 245.00
# |   |   |--- days_since_last_order <= 204.00
# |   |   |   |--- class: 1
# |   |   |--- days_since_last_order >  204.00
# |   |   |   |--- class: 0
# |   |--- days_since_last_order >  245.00
# |   |   |--- class: 1
#
# `days_since_last_order` looks reasonable for a webshop

# Exercise 11
X_clustered = churn[['orders_last_year', 'avg_order_value']]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_clustered)
model = KMeans(
    n_clusters=3,
    n_init=10,
    random_state=42
)
model.fit(X_scaled)
churn['group'] = model.labels_
print(
    churn.groupby('group').agg(
        customers=('customer_id', 'count'),
        orders_avg=('orders_last_year', 'mean'),
        order_value_avg=('avg_order_value', 'mean'),
        churned_avg=('churned', 'mean'),
    ).round(2)
)
#        customers  orders_avg  order_value_avg  churned_avg
# group                                                     
# 0            527        5.63           456.33         0.21
# 1            291       11.08           460.46         0.10
# 2            182        7.76           960.22         0.15
#
# 0 - few orders (avg. 5.63) - churned the most (~21%)
# 1 - many orders (avg. 11.08)
# 2 - big order value (avg. 960.22)
