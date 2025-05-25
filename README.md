
# Blood Demand Predictor – LSTM & ARIMA

Hi there! 👋 This project was created for our final course project, where we tackled the challenge of predicting blood demand for blood banks.

We explored both **ARIMA** and **LSTM** models for time series forecasting. While ARIMA gave us a solid baseline, we decided to go with **LSTM** as our main model because it can take more real-world factors into account.

### 💡 Why LSTM?

Unlike traditional models, our LSTM-based predictor looks at a variety of important features, including:

* Daily temperature
* Public events
* Day of the week
* Whether it’s a weekend or not
* The season of the year

This gives it a better understanding of the real patterns behind blood demand, helping blood banks plan ahead more effectively.

### 🛠️ What We Built

* A FastAPI backend with endpoints for predictions
* Deployed the app on **Hugging Face Spaces**
* Published our trained model on the **Hugging Face Model Hub**

### 🚀 Try It Out

👉 **Live App:** [Blood Demand Predictor](https://yohannes-07-blood-demand-prediction.hf.space/predict_all)
👉 **Model on Hugging Face:** [LSTM Blood Demand Predictor](https://huggingface.co/yohannes-07/lstm-blood-demand-predictor)

