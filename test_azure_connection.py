"""
Test script to verify Azure OpenAI connection and find available deployments
"""
import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain_core.messages import HumanMessage

load_dotenv()

# Get Azure OpenAI credentials
azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "")
azure_api_key = os.getenv("AZURE_OPENAI_API_KEY", "")
api_version = os.getenv("OPENAI_API_VERSION", "2024-12-01-preview")

print("="*60)
print("Azure OpenAI Connection Test")
print("="*60)
print(f"Endpoint: {azure_endpoint}")
print(f"API Version: {api_version}")
print()

# Common deployment names to try (including various naming patterns)
common_deployments = [
    # GPT-4o variants
    "gpt-4o", "gpt4o", "gpt-4o-mini", "gpt4o-mini",
    # GPT-4 variants
    "gpt-4", "gpt4", "gpt-4-32k", "gpt-4-turbo", "gpt-4-turbo-preview",
    # GPT-3.5 variants
    "gpt-35-turbo", "gpt-35-turbo-16k", "gpt-3.5-turbo", "gpt35-turbo",
    # Common custom names
    "my-gpt4", "my-gpt-4", "my-gpt35", "azure-gpt4", "azure-gpt-4",
    "deployment", "chatgpt", "default"
]

print("Testing common deployment names:")
print("-" * 60)

for deployment_name in common_deployments:
    try:
        print(f"\nTrying deployment: {deployment_name}...", end=" ")

        llm = AzureChatOpenAI(
            azure_endpoint=azure_endpoint,
            api_key=azure_api_key,
            api_version=api_version,
            azure_deployment=deployment_name,
            temperature=0.3,
            max_tokens=100
        )

        # Test with a simple message
        messages = [HumanMessage(content="Say 'Hello, Azure!' if you can hear me.")]
        response = llm.invoke(messages)

        print("✓ SUCCESS!")
        print(f"Response: {response.content}")
        print(f"\n{'='*60}")
        print(f"✓ Working deployment found: {deployment_name}")
        print(f"{'='*60}")
        print(f"\nUpdate your config.py to use this deployment name:")
        print(f"model: str = \"{deployment_name}\"")
        break

    except Exception as e:
        error_msg = str(e)
        if "DeploymentNotFound" in error_msg:
            print("✗ Not found")
        else:
            print(f"✗ Error: {error_msg[:100]}")
else:
    print("\n" + "="*60)
    print("⚠ No working deployment found from common names")
    print("="*60)
    print("\nPlease check your Azure OpenAI portal to find your actual deployment name.")
    print("Then update config.py with the correct deployment name.")
