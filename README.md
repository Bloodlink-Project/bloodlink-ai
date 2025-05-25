# Blood Demand Predictor using LSTM & ARIMA

This project is developed as part of our final course project. It aims to forecast blood demand for blood banks using two time series models: **ARIMA** and **LSTM**.

## 🧠 Why LSTM?

While ARIMA serves as a baseline model, we chose **LSTM** as our primary predictor due to its ability to capture complex temporal patterns and consider multiple influential features:

* Temperature
* Special events
* Day of the week
* Weekend vs. Weekday
* Season of the year

These contextual features help improve the accuracy of blood demand forecasting, which is critical for efficient inventory management in blood banks.

## 🔧 Deployment & API

* We developed FastAPI endpoints for both training and inference.
* The model is deployed and live on **Hugging Face Spaces**.
* The trained LSTM model is also pushed to the **Hugging Face Model Hub** for easy reuse.

## 🚀 Try It Out

You can interact with the model via our API on Hugging Face Spaces.

---

Let me know if you'd like to include links, screenshots, or more technical details like endpoint usage or data format.
