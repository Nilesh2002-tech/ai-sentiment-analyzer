import streamlit as st
import requests
import json
import pandas as pd
import plotly.express as px
from datetime import datetime
import os

# Configuration
API_URL = "https://238n8l7t4j.execute-api.us-west-2.amazonaws.com/prod/"
DATA_FILE = "sentiment_data.json"

# Emoji mapping
SENTIMENT_EMOJIS = {
    "positive": "😊",
    "negative": "😞", 
    "neutral": "😐"
}

def load_data():
    """Load sentiment data from file"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_data(data):
    """Save sentiment data to file"""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f)

def analyze_sentiment(message):
    """Call the Lambda function to analyze sentiment"""
    try:
        response = requests.post(
            API_URL,
            headers={"Content-Type": "application/json"},
            json={"message": message}
        )
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"API Error: {response.status_code}")
            return None
    except Exception as e:
        st.error(f"Connection Error: {str(e)}")
        return None

def main():
    st.set_page_config(page_title="Sentiment Analyzer", page_icon="🎭", layout="wide")
    
    st.title("🎭 Sentiment Analyzer")
    st.markdown("Analyze the sentiment of your messages using AI!")
    
    # Input section
    st.header("📝 Enter Your Message")
    user_message = st.text_area("Type your message here:", height=100)
    
    col1, col2 = st.columns([1, 4])
    with col1:
        analyze_button = st.button("🔍 Analyze Sentiment", type="primary")
    
    if analyze_button and user_message:
        with st.spinner("Analyzing sentiment..."):
            result = analyze_sentiment(user_message)
            
            if result:
                sentiment = result.get('result', 'neutral')
                emoji = SENTIMENT_EMOJIS.get(sentiment, "🤔")
                
                # Display result
                st.success(f"Sentiment: {sentiment.title()} {emoji}")
                
                # Save to data
                data = load_data()
                data.append({
                    "message": user_message,
                    "sentiment": sentiment,
                    "timestamp": datetime.now().isoformat()
                })
                save_data(data)
                
                st.rerun()
    
    # Display analytics
    data = load_data()
    if data:
        st.header("📊 Sentiment Analytics")
        
        df = pd.DataFrame(data)
        sentiment_counts = df['sentiment'].value_counts()
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Pie chart
            fig_pie = px.pie(
                values=sentiment_counts.values,
                names=sentiment_counts.index,
                title="Sentiment Distribution"
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            # Bar chart with emojis
            sentiment_data = []
            for sentiment, count in sentiment_counts.items():
                emoji = SENTIMENT_EMOJIS.get(sentiment, "🤔")
                sentiment_data.append({
                    "Sentiment": f"{sentiment.title()} {emoji}",
                    "Count": count
                })
            
            chart_df = pd.DataFrame(sentiment_data)
            fig_bar = px.bar(
                chart_df,
                x="Sentiment",
                y="Count",
                title="Sentiment Counts"
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        
        # Recent messages
        st.header("📋 Recent Messages")
        for item in reversed(data[-5:]):  # Show last 5 messages
            sentiment = item['sentiment']
            emoji = SENTIMENT_EMOJIS.get(sentiment, "🤔")
            timestamp = datetime.fromisoformat(item['timestamp']).strftime("%Y-%m-%d %H:%M")
            
            with st.expander(f"{emoji} {sentiment.title()} - {timestamp}"):
                st.write(item['message'])
        
        # Clear data button
        if st.button("🗑️ Clear All Data"):
            if os.path.exists(DATA_FILE):
                os.remove(DATA_FILE)
            st.success("Data cleared!")
            st.rerun()
    
    else:
        st.info("No sentiment data yet. Analyze some messages to see insights! 📈")

if __name__ == "__main__":
    main()