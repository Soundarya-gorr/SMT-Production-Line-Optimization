import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import json
import os
from pathlib import Path
import hashlib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# =============================
# AUTHENTICATION SETUP
# =============================

USERS_FILE = "users.json"

def load_users():
    """Load users from JSON file"""
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_users(users):
    """Save users to JSON file"""
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=4)

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password, email):
    """Register a new user"""
    users = load_users()
    
    if username in users:
        return False, "Username already exists!"
    
    if len(password) < 6:
        return False, "Password must be at least 6 characters!"
    
    users[username] = {
        "password": hash_password(password),
        "email": email
    }
    save_users(users)
    return True, "Registration successful! Please login."

def authenticate_user(username, password):
    """Authenticate user credentials"""
    users = load_users()
    
    if username not in users:
        return False, "Username not found!"
    
    if users[username]["password"] != hash_password(password):
        return False, "Incorrect password!"
    
    return True, "Login successful!"

def login_page():
    """Display login page"""
    st.set_page_config(page_title="SMT Optimization - Login", layout="centered")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.title("🏭 SMT Production Line")
        st.subheader("Login")
        
        login_tab, register_tab = st.tabs(["Login", "Register"])
        
        with login_tab:
            st.write("")
            username = st.text_input("Username", key="login_user")
            password = st.text_input("Password", type="password", key="login_pass")
            
            if st.button("Login", use_container_width=True, key="login_btn"):
                if username and password:
                    success, message = authenticate_user(username, password)
                    if success:
                        st.session_state.logged_in = True
                        st.session_state.username = username
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)
                else:
                    st.warning("Please enter both username and password!")
        
        with register_tab:
            st.write("")
            new_username = st.text_input("Choose Username", key="reg_user")
            new_email = st.text_input("Email Address", key="reg_email")
            new_password = st.text_input("Choose Password", type="password", key="reg_pass")
            confirm_password = st.text_input("Confirm Password", type="password", key="reg_confirm")
            
            if st.button("Register", use_container_width=True, key="register_btn"):
                if not new_username or not new_email or not new_password:
                    st.warning("Please fill in all fields!")
                elif new_password != confirm_password:
                    st.error("Passwords do not match!")
                else:
                    success, message = register_user(new_username, new_password, new_email)
                    if success:
                        st.success(message)
                    else:
                        st.error(message)

def main_app():
    """Display main application"""
    st.set_page_config(page_title="SMT Production Line Optimization", layout="wide")
    
    # Sidebar with user info and logout
    with st.sidebar:
        st.write(f"👤 **Logged in as:** {st.session_state.username}")
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.username = None
            st.rerun()
        st.divider()
    
    # =============================
    # TITLE
    # =============================
    st.title("🏭 SMT Production Line Optimization")

    # =============================
    # FILE UPLOAD
    # =============================
    uploaded_file = st.file_uploader("Upload SMT Dataset CSV", type=["csv"])

    if uploaded_file is not None:

        # Load dataset
        data = pd.read_csv(uploaded_file)

        st.subheader("📊 Dataset Preview")
        st.write(data.head())

        # =============================
        # BASIC VALIDATION
        # =============================
        st.subheader("🔍 Data Info")
        st.write(data.describe())

        # =============================
        # ML MODEL TRAINING
        # =============================
        st.subheader("🤖 Model Training")

        X = data[['Printer_Time','PickPlace_Time','Reflow_Time','Inspection_Time']]
        y = data['Total_Time']

        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        model = LinearRegression()
        model.fit(X_train, y_train)

        accuracy = model.score(X_test, y_test)

        st.success(f"Model Accuracy: {round(accuracy, 2)}")

        # =============================
        # PRODUCTION TIME PREDICTION & BOTTLENECK ANALYSIS
        # =============================
        st.subheader("🔮 Production Time Prediction & Bottleneck Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Enter Machine Times (seconds):**")
            p = st.number_input("Printer Time", 10, 50, 12, key="printer")
            pp = st.number_input("Pick & Place Time", 20, 60, 30, key="pickplace")
            r = st.number_input("Reflow Time", 15, 40, 25, key="reflow")
            i = st.number_input("Inspection Time", 5, 20, 10, key="inspection")

        with col2:
            if st.button("🔍 Analyze & Predict"):
                # Create input data for prediction
                input_times = [[p, pp, r, i]]
                prediction = model.predict(input_times)

                st.success(f"**Predicted Total Production Time: {round(prediction[0], 2)} seconds**")

                # Calculate efficiency
                IDEAL_TIME = 75
                efficiency = IDEAL_TIME / prediction[0]
                st.info(f"**Production Efficiency: {round(efficiency * 100, 1)}%**")

                # Bottleneck detection based on input times
                times_dict = {
                    'Printer_Time': p,
                    'PickPlace_Time': pp,
                    'Reflow_Time': r,
                    'Inspection_Time': i
                }

                bottleneck = max(times_dict, key=times_dict.get)
                bottleneck_time = times_dict[bottleneck]

                st.error(f"🚨 **Bottleneck Detected: {bottleneck.replace('_Time', '').replace('_', ' ')}**")
                st.write(f"Time: {bottleneck_time} seconds")

                # Optimization suggestions
                st.subheader("🛠️ Optimization Solutions")

                def suggest_optimization(b):
                    suggestions = {
                        'Printer_Time': [
                            "• Optimize stencil alignment and cleaning procedures",
                            "• Implement automated solder paste inspection",
                            "• Upgrade to higher-speed printing technology",
                            "• Train operators on best printing practices"
                        ],
                        'PickPlace_Time': [
                            "• Add parallel Pick & Place machines",
                            "• Increase machine speed and optimize placement algorithms",
                            "• Implement component pre-orientation systems",
                            "• Upgrade to faster placement heads"
                        ],
                        'Reflow_Time': [
                            "• Optimize oven temperature profile",
                            "• Implement real-time temperature monitoring",
                            "• Upgrade to faster conveyor systems",
                            "• Use nitrogen atmosphere for better heat transfer"
                        ],
                        'Inspection_Time': [
                            "• Implement automated optical inspection (AOI)",
                            "• Upgrade to faster inspection cameras",
                            "• Use statistical process control to reduce inspection frequency",
                            "• Implement inline inspection systems"
                        ]
                    }
                    return suggestions.get(b, ["• General process optimization needed"])

                suggestions = suggest_optimization(bottleneck)
                for suggestion in suggestions:
                    st.write(suggestion)

                # Visual representation
                st.subheader("📊 Time Distribution")
                fig, ax = plt.subplots(figsize=(10, 6))
                machines = ['Printer', 'Pick & Place', 'Reflow', 'Inspection']
                times = [p, pp, r, i]
                colors = ['red' if t == bottleneck_time else 'blue' for t in times]

                bars = ax.bar(machines, times, color=colors)
                ax.set_ylabel('Time (seconds)')
                ax.set_title('Machine Time Analysis')
                ax.axhline(y=IDEAL_TIME/4, color='green', linestyle='--', label=f'Ideal per machine ({IDEAL_TIME/4:.1f}s)')
                ax.legend()

                # Add value labels on bars
                for bar, time in zip(bars, times):
                    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                           f'{time}s', ha='center', va='bottom')

                st.pyplot(fig)

        # =============================
        # HISTORICAL ANALYSIS
        # =============================
        st.subheader("📈 Historical Bottleneck Analysis")

        avg_time = data.mean(numeric_only=True)
        historical_bottleneck = avg_time.idxmax()

        st.write(f"**Most common bottleneck from historical data: {historical_bottleneck.replace('_Time', '').replace('_', ' ')}**")

        # Historical graph
        fig, ax = plt.subplots()
        avg_time[['Printer_Time','PickPlace_Time','Reflow_Time','Inspection_Time']].plot(kind='bar', ax=ax, color='skyblue')
        ax.set_title('Average Machine Times (Historical Data)')
        ax.set_ylabel('Time (seconds)')
        st.pyplot(fig)

    else:
        st.warning("Please upload a dataset to continue.")


# =============================
# MAIN EXECUTION
# =============================
if __name__ == "__main__":
    # Initialize session state
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "username" not in st.session_state:
        st.session_state.username = None
    
    # Show login page or main app based on authentication status
    if st.session_state.logged_in:
        main_app()
    else:
        login_page()