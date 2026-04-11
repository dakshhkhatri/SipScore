🍷 SipScore - Wine Quality Prediction

SipScore is a machine learning web application that predicts the quality of wine based on its chemical properties. The model is trained on the Wine Quality dataset and deployed using Streamlit.

[Live Demo 🚀](https://sipscore-zjbpcodhkbdfmtmwhrjzhe.streamlit.app/)

🚀 Features
- Predict wine quality instantly
- User-friendly Streamlit interface
- Uses advanced feature engineering for better accuracy
- Optimized Random Forest model



🧠 Machine Learning Approach

🔹Algorithm Used
- Random Forest Regressor (final model)
- Also experimented with XGBoost



 Feature Engineering
To improve model performance, new features were created:

- `total_acidity = fixed_acidity + volatile_acidity + citric_acid`
- `sulfur_ratio = free_sulfur_dioxide / total_sulfur_dioxide`
- `sulfur_alcohol = free_sulfur_dioxide * alcohol`
- `alcohol_density_ratio = alcohol / density`
- `ph_alcohol = pH * alcohol`

These features helped capture relationships between variables and improved prediction accuracy.

🔹 Handling Imbalanced Dataset
The dataset had imbalance in wine quality classes.

- Reduced over-represented classes
- Balanced dataset manually to improve generalization

🔹 Evaluation Metrics Used
- Mean Squared Error (MSE)
- R² Score (Coefficient of Determination)

 Final Model Performance:
- Test R² Score ≈ **0.65**
- Test MSE ≈ **0.35**
- Train R² Score ≈ **0.77**
- Train MSE  ≈ **0.30**



🛠️ Libraries Used
- Python
- NumPy
- Scikit-learn
- Streamlit


💻 How to Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py

🔥 Short Summary (for viva / quick explain)

- Built a wine quality prediction model using Random Forest  
- Performed feature engineering to improve relationships between variables  
- Handled imbalanced dataset by reducing dominant classes  
- Evaluated using MSE and R² score  
- Achieved ~0.65 R² on test data  
- Deployed using Streamlit with real-time prediction interface  
