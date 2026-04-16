import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# 1. LOAD DATA 
# Replace with the path to your extracted CSV file
df_raw = pd.read_csv('customer_support_tickets.csv')

# 2. CLEAN & PREPARE DATA
# Convert 'Date of Purchase' to datetime format 
df_raw['Date of Purchase'] = pd.to_datetime(df_raw['Date of Purchase'])

# Aggregate: Count number of purchases per day to get 'Daily Demand'
df_daily = df_raw.groupby('Date of Purchase').size().reset_index(name='Sales_Volume')
df_daily = df_daily.rename(columns={'Date of Purchase': 'date'})

# 3. FEATURE ENGINEERING (Time-based features)
# We create features to help the model learn patterns like "Weekends" or "Seasonality"
df_daily['year'] = df_daily['date'].dt.year
df_daily['month'] = df_daily['date'].dt.month
df_daily['day_of_week'] = df_daily['date'].dt.dayofweek
df_daily['day'] = df_daily['date'].dt.day

# 4. TRAIN-TEST SPLIT
# We use earlier data to train and the most recent data to test the forecast
train = df_daily.iloc[:-30]  # All data except last 30 days
test = df_daily.iloc[-30:]   # Last 30 days for evaluation

features = ['month', 'day_of_week', 'day']
X_train, y_train = train[features], train['Sales_Volume']
X_test, y_test = test[features], test['Sales_Volume']

# 5. MODELING (Random Forest Regressor)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 6. GENERATE FORECAST
test['Forecast'] = model.predict(X_test)
mae = mean_absolute_error(y_test, test['Forecast'])

# 7. BUSINESS VISUALIZATION
plt.figure(figsize=(12, 6))
plt.plot(train['date'].tail(60), train['Sales_Volume'].tail(60), label='Historical Sales', color='blue')
plt.plot(test['date'], test['Sales_Volume'], label='Actual Demand', color='green')
plt.plot(test['date'], test['Forecast'], label='Forecasted Demand', color='orange', linestyle='--')

plt.title('Demand Forecasting: Planning for the Next 30 Days', fontsize=14)
plt.xlabel('Date')
plt.ylabel('Units Sold')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

print(f"Business Insight: The model has an average error of {mae:.2f} units.")