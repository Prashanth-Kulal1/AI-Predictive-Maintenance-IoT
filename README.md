# 🚀 AI-Powered Predictive Maintenance System for IoT Devices

## 📌 Overview

This project is an end-to-end machine learning system that predicts industrial machine failures using simulated IoT sensor data. It replicates a real-world predictive maintenance workflow used in manufacturing plants, factories, automotive systems, power plants, and aviation maintenance.

The model analyzes machine operating conditions and predicts whether a machine is likely to fail, enabling proactive maintenance and reduced downtime.

---

## ❗ Problem Statement

Unexpected equipment failures can lead to:

* 🏭 Production downtime
* 💰 Expensive emergency repairs
* 📉 Reduced operational efficiency
* ⚠️ Safety risks in industrial environments

Traditional maintenance approaches are reactive or schedule-based. This project uses **AI-powered predictive maintenance** to forecast machine failures before breakdown.

---

## 🏭 Industry Relevance

Predictive maintenance is widely used in:

* Manufacturing Plants
* Smart Factories
* Power Generation Systems
* Automotive Assembly Lines
* Aviation Engine Monitoring

---

## 🎯 Project Objective

Build an industrial-style machine learning pipeline that:

1. Processes simulated industrial IoT sensor data
2. Learns machine failure patterns
3. Predicts machine breakdown probability
4. Generates maintenance alerts
5. Visualizes model performance

---

## 📊 Dataset

**Dataset Used:** AI4I 2020 Predictive Maintenance Dataset
**Source:** Kaggle (Mirrored from UCI Repository)

This dataset contains simulated industrial IoT sensor readings representing machine operating conditions and failure events.

---

## 🔍 Features Used

The model uses these simulated IoT sensor readings:

* Machine Type
* Air Temperature
* Process Temperature
* Rotational Speed
* Torque
* Tool Wear

### 🎯 Target Variable

* **Machine failure**

  * `0` → Healthy
  * `1` → Failure

---

## ⚠️ Data Leakage Handling

Failure subtype columns were removed during preprocessing:

* TWF
* HDF
* PWF
* OSF
* RNF

These columns directly indicate failure categories and would unrealistically inflate model performance if included during training.

---

## 🏗️ Project Architecture

```text id="x7pcd4"
Sensor Data / Historical Machine Logs
            ↓
   Data Preprocessing & Cleaning
            ↓
      Feature Engineering
            ↓
   Random Forest Classifier
            ↓
   Failure Prediction Engine
            ↓
      Maintenance Alerts
            ↓
   Evaluation & Visualization
```

---

## 🛠️ Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Joblib

---

## 📁 Project Structure

```text id="n7o0sy"
AI-Predictive-Maintenance-IoT/
│
├── data/
│   └── predictive_maintenance.csv
│
├── notebooks/
│   └── exploration.ipynb
│
├── src/
│   ├── preprocess.py
│   ├── train.py
│   ├── predict.py
│   └── visualize.py
│
├── models/
│   └── predictive_model.pkl
│
├── outputs/
│   ├── confusion_matrix.png
│   └── prediction_results.csv
│
├── images/
│   ├── architecture.png
│   ├── dataset_preview.png
│   ├── model_metrics.png
│   ├── healthy_prediction.png
│   └── failure_prediction.png
│
├── README.md
├── requirements.txt
└── main.py
```

---

## ⚙️ Installation

### Clone Repository

```bash id="ma4phu"
git clone https://github.com/Prashanth-Kulal1/AI-Predictive-Maintenance-IoT.git
cd AI-Predictive-Maintenance-IoT
```

### Create Virtual Environment

#### Windows

```bash id="5xwssw"
python -m venv venv
venv\Scripts\activate
```

#### Mac/Linux

```bash id="fw4gou"
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash id="j05ln8"
pip install -r requirements.txt
```

---

## ▶️ Run Project

```bash id="67j7pc"
python main.py
```

---

## 📈 Model Performance

### Random Forest Results

* **Accuracy:** 98.5%
* **Failure Precision:** 90%
* **Failure Recall:** 57%
* **Failure F1-Score:** 70%

---

## 🧠 Sample Prediction Output

```text id="mk8xry"
✅ Machine Healthy | Failure Probability: 0.00%
```

```text id="ifd4hs"
🚨 Failure Predicted | Failure Probability: 84.56%
```

---

## 📊 Confusion Matrix Interpretation

The confusion matrix helps evaluate:

* Correctly predicted healthy machines
* Correctly predicted failures
* Missed failures (False Negatives)
* False alarms (False Positives)

In predictive maintenance:

> Missing an actual failure is significantly more costly than generating a false alarm.

---

## 🎓 Key Learning Outcomes

This project demonstrates practical understanding of:

* Predictive Maintenance Systems
* Industrial IoT Analytics
* Sensor Data Processing
* Feature Engineering
* Classification Modeling
* Handling Class Imbalance
* Model Evaluation (Precision / Recall / F1)
* Confusion Matrix Analysis
* GitHub Project Structuring

---

## 🔮 Future Improvements

Potential enhancements:

* Add Streamlit Dashboard for Live Monitoring
* Implement Failure Probability Scoring
* Add Alert Severity Levels
* Use Time-Series Models (LSTM/GRU)
* Simulate Real-Time Sensor Streaming
* Deploy as Flask/Streamlit Web App

---


## 📸 Screenshots

### Dataset Preview

![Dataset Preview](images/dataset_preview.png)

### Confusion Matrix

![Confusion Matrix](outputs/confusion_matrix.png)

### Healthy Prediction

![Healthy Prediction](images/healthy_prediction.png)

### Failure Prediction

![Failure Prediction](images/failure_prediction.png)

---

## 👨‍💻 Author

**Prashanth Kulal**

* GitHub: https://github.com/Prashanth-Kulal1
* LinkedIn: www.linkedin.com/in/prashanth-kulal-10266328b

---

## 📄 License

This project is for educational and portfolio purposes.

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!
