import json
import boto3

def lambda_handler(event, context):
    print(f"Event received: {json.dumps(event)}")
    try:
        body_content = event.get('body')
        print(f"Body content: {body_content}")
        
        if not body_content:
            return {
                'statusCode': 400,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({'error': 'Request body is required'})
            }
        
        body = json.loads(event['body'])
        message = body['message']
        
        bedrock = boto3.client('bedrock-runtime')
        
        prompt = f"<|begin_of_text|><|start_header_id|>user<|end_header_id|>\nAnalyze the sentiment of this message and respond with only one word: positive, negative, or neutral.\n\nMessage: {message}<|eot_id|><|start_header_id|>assistant<|end_header_id|>"
        
        payload = {
            "prompt": prompt,
            "max_gen_len": 10,
            "temperature": 0.1
        }
        
        response = bedrock.invoke_model(
            modelId='meta.llama3-8b-instruct-v1:0',
            body=json.dumps(payload)
        )
        
        result = json.loads(response['body'].read())
        sentiment = result['generation'].strip().lower()
        
        # Ensure valid sentiment response
        if sentiment not in ['positive', 'negative', 'neutral']:
            sentiment = 'neutral'
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({'message': message, 'result': sentiment})
        }
        
    except KeyError:
        return {
            'statusCode': 400,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'error': 'Missing message in request body'})
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'error': str(e)})
        }