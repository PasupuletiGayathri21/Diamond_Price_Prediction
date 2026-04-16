Diamond Price Prediction

This project predicts the price of diamonds using Machine Learning techniques. It includes data analysis, model building, hyperparameter tuning, and deployment using a web application.

Project Overview

Built a regression model to estimate diamond prices based on features such as carat, cut, color, clarity, and dimensions.
Performed data preprocessing and optimized model performance using hyperparameter tuning.
Deployed the final model using Streamlit for real-time predictions.

Technologies Used

- Programming: Python
- Libraries: Pandas, NumPy, Scikit-learn
- Visualization: Matplotlib, Seaborn
- Model: Random Forest Regressor
- Deployment: Streamlit
- Model Saving: Pickle

Model Details

- Algorithm: Random Forest Regressor
- Target Variable: Price
- Technique Used: Hyperparameter Tuning (GridSearchCV / RandomizedSearchCV)
- Performance: R² Score ≈ 0.97

Project Structure

Diamond_Project/
│
├── app.py
├── notebook.ipynb
├── random_forest_model.pkl
├── features.pkl
├── requirements.txt
└── README.md

How to Run the Project

1. Install Dependencies

pip install -r requirements.txt

2. Run the Application

streamlit run app.py

Features

- Predict diamond prices instantly
- User-friendly interface using Streamlit
- Improved accuracy using hyperparameter tuning

Future Improvements

- Add feature engineering techniques
- Further optimize model performance
- Deploy application online (Streamlit Cloud)

Note

The trained model file (`random_forest_model.pkl`) is not included due to GitHub file size limits.
To generate the model, please run the notebook file.

Author

Pasupuleti Gayathri