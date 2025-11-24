from aws_cdk import (
    Stack,
    aws_lambda as _lambda,
    aws_apigateway as apigateway,
    aws_iam as iam,
)
from constructs import Construct

class SentimentAnalyserStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Hello World Lambda function
        hello_lambda = _lambda.Function(
            self, "HelloWorldFunction",
            runtime=_lambda.Runtime.PYTHON_3_9,
            handler="hello_world.lambda_handler",
            code=_lambda.Code.from_asset("lambda")
        )

        # API Gateway
        api = apigateway.LambdaRestApi(
            self, "HelloWorldApi",
            handler=hello_lambda
        )

        # Sentiment Analyzer Lambda function
        sentiment_lambda = _lambda.Function(
            self, "SentimentAnalyzerFunction",
            runtime=_lambda.Runtime.PYTHON_3_9,
            handler="bedrock_lambda.lambda_handler",
            code=_lambda.Code.from_asset("lambda")
        )

        # Bedrock permissions
        sentiment_lambda.add_to_role_policy(
            iam.PolicyStatement(
                actions=["bedrock:InvokeModel"],
                resources=["arn:aws:bedrock:*::foundation-model/meta.llama3-8b-instruct-v1:0"]
            )
        )

        # Sentiment Analyzer API Gateway
        sentiment_api = apigateway.LambdaRestApi(
            self, "SentimentAnalyzerApi",
            handler=sentiment_lambda
        )
