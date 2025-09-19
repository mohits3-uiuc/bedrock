import boto3
import json

def lambda_handler(event, context):
    bedrock = boto3.client("bedrock-runtime", region_name="us-east-1")
    model_id = "amazon.titan-text-express-v1"  # Or another Titan model ID

    prompt = "what is generative AI?"

    body = {
        "inputText": prompt
    }

    response = bedrock.invoke_model(
        modelId=model_id,
        body=json.dumps(body),
        accept="application/json",
        contentType="application/json"
    )

    result = json.loads(response['body'].read())
    return {
        "statusCode": 200,
        "body": result
    }
