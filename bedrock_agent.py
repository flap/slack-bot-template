import boto3
from botocore.exceptions import ClientError
from config import AWS_REGION, BEDROCK_MODEL_ID

client = boto3.client("bedrock-runtime", region_name=AWS_REGION)


def invoke_nova(prompt: str) -> dict:
    """Invoke Amazon Nova Lite via Bedrock Converse API and return response with metrics."""
    conversation = [{"role": "user", "content": [{"text": prompt}]}]
    
    response = client.converse(
        modelId=BEDROCK_MODEL_ID,
        messages=conversation,
        inferenceConfig={"maxTokens": 1024, "temperature": 0.7},
    )
    
    text = response["output"]["message"]["content"][0]["text"]
    usage = response.get("usage", {})
    
    return {
        "text": text,
        "input_tokens": usage.get("inputTokens", 0),
        "output_tokens": usage.get("outputTokens", 0),
        "total_tokens": usage.get("totalTokens", 0),
    }
