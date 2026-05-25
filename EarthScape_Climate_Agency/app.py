from flask import Flask, render_template, request, redirect, session, flash
from pymongo import MongoClient
import pandas as pd
import plotly.express as px
import plotly.io as pio
import numpy as np
import os

app = Flask(__name__)
app.secret_key = "earthscape_secret_key" # Replace with environment variable in production

# MongoDB Connection
try:
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
    db = client["EarthScape"]
    users_collection = db["Users"]
    client.admin.command('ping')
    mongo_available = True
except Exception as e:
    print(f"Warning: MongoDB not available. {e}")
    mongo_available = False

@app.route('/')
def index():
    if 'username' in session:
        return redirect('/dashboard')
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    if mongo_available:
        user = users_collection.find_one({"username": username})
        # Simplified authentication for demonstration
        if user and user.get("password_hash") == password: 
            session['username'] = username
            session['role'] = user.get('role', 'Viewer')
            return redirect('/dashboard')
        else:
            flash("Invalid credentials")
            return redirect('/')
    else:
        # Dummy login if Mongo is offline
        if username == "admin_master" and password == "hashed_string_admin":
            session['username'] = username
            session['role'] = 'Admin'
            return redirect('/dashboard')
        elif username == "admin" and password == "admin":
            session['username'] = username
            session['role'] = 'Admin'
            return redirect('/dashboard')
        flash("MongoDB not connected. Use admin/admin for demo.")
        return redirect('/')

@app.route('/logout')
def logout():
    session.pop('username', None)
    session.pop('role', None)
    return redirect('/')

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect('/')
    
    # Mock data for HDFS summary
    hdfs_summary = {
        "total_datasets": 15,
        "total_size_gb": 450.5,
        "processed_records": "2.5 Billion",
        "active_nodes": 4
    }
    
    return render_template('dashboard.html', 
                           username=session['username'], 
                           role=session['role'],
                           summary=hdfs_summary)

@app.route('/visualizations')
def visualizations():
    if 'username' not in session:
        return redirect('/')
        
    # Generate mock processed data for Plotly chart
    dates = pd.date_range(start='2020-01-01', periods=60, freq='ME')
    df = pd.DataFrame({
        'Date': dates,
        'Temperature_C': np.random.normal(15, 3, 60) + np.linspace(0, 1.5, 60),
        'CO2_ppm': np.random.normal(400, 5, 60) + np.linspace(0, 15, 60)
    })
    
    # Create interactive Plotly figure
    fig = px.line(df, x='Date', y=['Temperature_C', 'CO2_ppm'], 
                  title='Global Climate Trends')
    
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    
    # Convert plot to HTML
    plot_html = pio.to_html(fig, full_html=False)
    
    return render_template('visualizations.html', plot_html=plot_html)

if __name__ == '__main__':
    os.makedirs('templates', exist_ok=True)
    app.run(debug=True, port=5000)
