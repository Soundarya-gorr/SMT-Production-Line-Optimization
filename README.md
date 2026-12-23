# 🏭 SMT Production Line Optimization Using Machine Learning

## 📌 Project Overview

SMT Production Line Optimization is a Python-based web application developed to predict production time and identify bottlenecks in the Surface Mount Technology (SMT) manufacturing process using Machine Learning.

The application analyses machine processing times, predicts total production time, identifies the machine with the highest processing time, and provides optimization suggestions to improve production efficiency.

## 🎯 Project Objectives

- Predict total production time using Machine Learning.
- Identify bottlenecks in the SMT production line.
- Analyse individual machine processing times.
- Provide suggestions to improve production efficiency.
- Visualize production data using graphs.
- Analyse historical production performance.
- Provide user registration and login functionality.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application development |
| Pandas | Data processing and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Scikit-learn | Machine Learning |
| JSON | User data storage |
| Hashlib | Password hashing |

## 🤖 Machine Learning Algorithm

**Linear Regression**

Linear Regression is used to predict the total production time based on four machine processing times.

Input Features:
- Printer Time
- Pick & Place Time
- Reflow Time
- Inspection Time

Target Variable:
- Total Production Time

The dataset is divided into:
- 80% Training Data
- 20% Testing Data

The model performance is evaluated using the R² score.

## ⚙️ Key Features

### 1. User Authentication
- User registration
- User login
- Password hashing
- Logout functionality

### 2. Dataset Upload and Analysis
- Upload SMT production datasets in CSV format.
- Preview uploaded datasets.
- Display statistical information.
- Analyse production data.

### 3. Production Time Prediction
- Enter individual machine processing times.
- Predict total production time.
- Calculate production efficiency.

### 4. Bottleneck Detection
- Identify the machine with the highest processing time.
- Display the detected bottleneck.
- Highlight the bottleneck machine.

### 5. Optimization Suggestions
Provides recommendations based on the detected bottleneck to improve machine performance and reduce production delays.

### 6. Data Visualization
- Machine processing time comparison.
- Historical average machine time analysis.
- Graphical representation using Matplotlib.

## 📂 Project Structure

```text
SMT-Production-Line-Optimization/
│
├── app.py
├── transform_data.py
├── smt_dataset.csv
├── smt_real_world_dataset.csv
├── manufacturing_defects.csv
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
```

## 🚀 Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/Soundarya-gorr/SMT-Production-Line-Optimization.git
```

### Step 2: Navigate to the Project Folder

```bash
cd SMT-Production-Line-Optimization
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

### Step 5: Open the Application

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## 📊 Project Workflow

1. Start the Streamlit application.
2. Register or log in.
3. Upload the SMT production dataset.
4. Analyse the uploaded data.
5. Train the Linear Regression model.
6. Enter machine processing times.
7. Predict total production time.
8. Detect the production bottleneck.
9. View optimization suggestions.
10. Analyse graphical and historical production data.

## 🔮 Future Enhancements

- Implement advanced Machine Learning algorithms.
- Add real-time production monitoring.
- Improve prediction accuracy.
- Develop an interactive production dashboard.
- Integrate a database for user and production data management.
- Add downloadable production analysis reports.

## 👩‍💻 Developed By

**Soundarya Gorr**

Project: SMT Production Line Optimization Using Machine Learning

GitHub: https://github.com/Soundarya-gorr

---

⭐ If you find this project useful, feel free to explore the repository!