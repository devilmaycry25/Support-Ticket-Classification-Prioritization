📈 Model Performance & Results
The system utilizes a Random Forest Regressor, chosen for its ability to handle non-linear patterns and holiday spikes better than traditional linear models.

Average Confidence: ~70% - 85% (depending on data density).

Key Metric (MAE): The Mean Absolute Error represents the "average miss."

Insight: The model successfully captures the 1-2 day lead-up to major holidays, providing a window for operational preparation.

💡 Business Recommendations
Safety Buffer: Always maintain a "Safety Stock" equal to the Mean Absolute Error (MAE) reported by the script. If the forecast says 100 units and the MAE is 5, stock 105.

Staffing Alignment: Increase customer support staffing 48 hours after a forecasted sales peak, as ticket volume typically lags behind purchase dates.

Promotion Timing: Use the holiday forecaster to identify "dead zones" (extended periods with no holidays) to launch artificial sales events and maintain cash flow.

  <img width="1200" height="600" alt="Image" src="https://github.com/user-attachments/assets/3b6038c7-21fc-4fe7-94f2-ae1d467d28d5" />
