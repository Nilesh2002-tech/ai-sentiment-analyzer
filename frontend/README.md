# Sentiment Analyzer Frontend

A Streamlit web application for sentiment analysis using AWS Bedrock.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Update API URL in `app.py`:
   - Replace `YOUR_API_GATEWAY_URL_HERE` with your actual API Gateway URL

3. Run the application:
```bash
streamlit run app.py
```

## Features

- 🎭 Real-time sentiment analysis with emojis
- 📊 Interactive charts (pie and bar charts)
- 📋 Recent message history
- 🗑️ Data management (clear all data)
- 💾 Local data storage in JSON format