# Flight Delay Prediction

## Project Overview
This project is a Machine Learning application designed to predict flight delays. It utilizes a trained model to analyze various flight parameters and estimate the likelihood and duration of delays. The project includes a user-friendly dashboard built with Streamlit for easy interaction.

## Features
-   **Predictive Model:** Uses a robust ML model (Random Forest/Gradient Boosting - inferred from performance) to predict delay minutes.
-   **Interactive Dashboard:** A web-based interface allowing users to input flight details (Airline, Origin, Destination, Time, etc.) and get instant predictions.
-   **Risk Assessment:** Categorizes flights into Low, Moderate, or High risk based on predicted delay.

## Technology Stack
-   **Python:** Core programming language.
-   **Streamlit:** For the web dashboard.
-   **Scikit-Learn:** For model training and inference.
-   **Pandas & NumPy:** For data manipulation.
-   **Git LFS:** For managing large dataset and model files.

## Installation

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/MehtabSingh3711/FlightDelayPrediction.git
    cd FlightDelayPrediction
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Dashboard**
    ```bash
    streamlit run dashboard.py
    ```

## Usage
1.  Open the dashboard in your browser (usually `http://localhost:8501`).
2.  Select the **Date**, **Airline**, **Origin**, and **Destination**.
3.  Enter **Departure** and **Arrival** times.
4.  Click **Analyze Risk** to see the predicted delay and risk category.

## File Structure
-   `dashboard.py`: Main Streamlit application file.
-   `utils.py`: Helper functions for data processing and mapping.
-   `Flight_Model.joblib`: Trained machine learning model (stored via Git LFS).
-   `Flight-Delay-Data*.parquet`: Dataset files (stored via Git LFS).
-   `Flight_Delay_Prediction.ipynb`: Jupyter notebook used for training the model.
