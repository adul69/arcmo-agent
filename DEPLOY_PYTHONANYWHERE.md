# 🚀 PythonAnywhere Deployment Guide

## Step 1: Login
- Go to https://www.pythonanywhere.com/
- Login with username: **Adul69**

## Step 2: Open Web Tab
- Click on **Web** tab in the dashboard

## Step 3: Add New Web App
- Click **Add a new web app**
- Choose **Manual configuration**
- Choose **Python 3.10**

## Step 4: Set Source Code
- In the **Code** section:
  - Source code: `/home/Adul69/arcmo-agent`
  - Working directory: `/home/Adul69/arcmo-agent`

## Step 5: Configure WSGI
- Click on the WSGI configuration file link
- Replace ALL content with the content from `pythonanywhere_wsgi.py`

## Step 6: Install Dependencies
- Open **Bash console** and run:
```bash
cd ~/arcmo-agent
pip install -r requirements.txt
```

## Step 7: Reload
- Go back to **Web** tab
- Click the green **Reload** button

## Step 8: Visit
- Your app is live at: https://Adul69.pythonanywhere.com/
