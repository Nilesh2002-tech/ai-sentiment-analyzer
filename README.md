# Sentiment Analyzer - Complete AWS CDK Package

A serverless sentiment analysis application using AWS Bedrock, Lambda, and Streamlit frontend.

## 🤖 Features

- **AWS Bedrock Integration** - Uses Meta Llama3-8b model
- **Serverless Architecture** - AWS Lambda functions
- **API Gateway** - RESTful API endpoints
- **Streamlit Frontend** - Beautiful web interface with emojis
- **Real-time Analysis** - Instant sentiment detection
- **Data Visualization** - Charts and analytics
- **Message History** - Recent analysis results

## 🏗️ Architecture

- **Backend**: AWS CDK + Lambda + Bedrock
- **Frontend**: Streamlit with interactive UI
- **API**: RESTful endpoints via API Gateway
- **AI Model**: Meta Llama3-8b-instruct-v1:0

## 📁 Project Structure

```
sentiment-analyzer-complete/
├── README.md                    # This file
├── app.py                      # CDK app entry point
├── cdk.json                    # CDK configuration
├── requirements.txt            # Python dependencies
├── requirements-dev.txt        # Development dependencies
├── sentiment_analyser/
│   └── sentiment_analyser_stack.py # CDK stack definition
├── lambda/
│   ├── hello_world.py          # Hello World Lambda
│   └── bedrock_lambda.py       # Sentiment analysis Lambda
└── frontend/
    ├── app.py                  # Streamlit application
    ├── requirements.txt        # Frontend dependencies
    └── README.md               # Frontend documentation
```

## 🚀 Quick Start

### 1. Deploy Backend (AWS CDK)
```bash
# Install dependencies
pip install -r requirements.txt

# Bootstrap CDK (first time only)
cdk bootstrap

# Deploy stack
cdk deploy
```

### 2. Run Frontend
```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py
```

### 3. Update API URL
- Copy API Gateway URL from CDK output
- Update `API_URL` in `frontend/app.py`

## 🎯 API Endpoints

After deployment, you'll get:
- **Sentiment API**: `POST /prod/` - Analyze sentiment
- **Hello World**: `GET /prod/` - Test endpoint

## 📊 Streamlit Features

- **🎭 Emoji Responses** - Visual sentiment indicators
- **📈 Analytics Charts** - Pie and bar charts
- **📋 Message History** - Recent analysis results
- **🗑️ Data Management** - Clear data functionality

## 🤖 AI Model

- **Model**: Meta Llama3-8b-instruct-v1:0
- **Provider**: AWS Bedrock
- **Response**: positive, negative, neutral
- **Processing**: Real-time analysis

## 🔧 Configuration

### Environment Variables
```bash
# AWS Configuration
AWS_REGION=us-west-2
AWS_PROFILE=your-profile

# Bedrock Model
MODEL_ID=meta.llama3-8b-instruct-v1:0
```

### CDK Stack
- **Lambda Functions**: Hello World + Sentiment Analyzer
- **API Gateway**: RESTful endpoints
- **IAM Permissions**: Bedrock model access

## 💡 Usage Examples

### API Request
```bash
curl -X POST https://your-api-url/prod/ \
  -H "Content-Type: application/json" \
  -d '{"message": "I love this product!"}'
```

### Response
```json
{
  "message": "I love this product!",
  "result": "positive"
}
```

## 🎨 Streamlit Interface

- **Input**: Text area for message input
- **Analysis**: Real-time sentiment detection
- **Results**: Emoji + sentiment label
- **Charts**: Visual analytics dashboard
- **History**: Recent analysis results

---

**Perfect for AI-powered sentiment analysis! 🚀**