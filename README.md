# 🎓 ANN-Based Student Performance Predictor

An AI-powered Student Performance Prediction System built using **Artificial Neural Networks (ANN)** and **TensorFlow/Keras**. This project predicts a student's academic performance category based on various academic and participation-related factors.

## 🚀 Project Overview

The Student Performance Predictor uses a Deep Learning model to analyze student-related information and classify their expected performance into categories such as:

- High
- Medium
- Low

The system provides a user-friendly web interface where users can enter student details and receive predictions.

## ✨ Features

- ANN-based deep learning model.
- Built using TensorFlow and Keras.
- Predicts student performance categories.
- Flask backend for model integration.
- Interactive web interface.
- JSON-based communication between frontend and backend.
- Displays prediction results to users.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| TensorFlow | Deep Learning |
| Keras | ANN model development |
| Pandas | Dataset handling |
| NumPy | Numerical operations |
| Scikit-learn | Train-test splitting and evaluation |
| Flask | Backend development |
| HTML | Web page structure |
| CSS | User interface styling |
| JavaScript | Frontend interaction |
| JSON | Data communication |

## 🧠 ANN Model Architecture

The Artificial Neural Network is developed using Keras Sequential API.

**Model Architecture:**

- Input Layer: 6 features
- Hidden Layer 1: 64 neurons (ReLU)
- Hidden Layer 2: 32 neurons (ReLU)
- Hidden Layer 3: 16 neurons (ReLU)
- Output Layer: Softmax activation

**Model Configuration:**
- Optimizer: Adam
- Learning Rate: 0.001
- Loss Function: Categorical Crossentropy
- Epochs: 50
- Batch Size: 32

## 📊 Dataset Features

The model uses the following six input features:

1. Attendance Percentage
2. Study Hours Per Week
3. Previous Score
4. Assignment Completion Percentage
5. Internal Assessment Score
6. Participation Score

**Target Variable:** `performance_category`

## 📁 Project Structure

```text
Student-Performance-Predictor/
│
├── model.py
├── app.py
├── performance_model.keras
├── performance_classes.json
├── month_3_ann_student_performance_dataset_15000.csv
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/USERNAME/Student-Performance-Predictor.git
```

### 2. Open Project Directory

```bash
cd Student-Performance-Predictor
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Train the Model (Optional)

If you want to retrain the ANN model:

```bash
python model.py
```

Make sure the dataset CSV file is available in the project directory.

### 5. Run the Application

```bash
python app.py
```

### 6. Open in Browser

```text
http://127.0.0.1:5000
```

Enter the required student information and click the prediction button to view the result.

## 🔄 How It Works

1. User enters student academic details through the web interface.
2. JavaScript collects the input data.
3. Data is converted into JSON format.
4. Flask receives the JSON request.
5. The trained ANN model processes the input.
6. The model predicts the performance category.
7. The prediction result is returned to the frontend.

## 🎯 Project Objective

The main objective of this project is to explore how Artificial Intelligence and Deep Learning can be used to analyze student academic performance and provide an automated prediction system.

## 🔮 Future Improvements

- Add student performance visualization.
- Improve model accuracy through hyperparameter tuning.
- Add student progress tracking.
- Develop an admin dashboard.
- Deploy the application online.

## 👨‍💻 Developer

**Yogesh Koushik**

B.Tech Computer Science and Engineering Student

**Interests:** Artificial Intelligence, Machine Learning, Deep Learning and Python Development.

---

⭐ If you find this project interesting, consider giving it a star!
