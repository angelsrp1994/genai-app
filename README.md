# GenAI Application using vLLM

This repository contains a GenAI application built using vLLM for model serving. The application provides an interface for users to interact with a language model, allowing them to generate text based on their input.

## API Endpoints

- `POST /api/conversations`: This endpoint accepts a JSON payload with the user's input and returns the generated text from the model.

```python
class ConversationRequest(BaseModel):
    conversation_id: str | None = None
    message: str
```

Example request:

```json
// For existing conversation
{
    "conversation_id": "12345",
    "message": "Hello, how are you?"
}

// For new conversation
{
    "message": "Hello, how are you?"
}
```

Example response:

```json
{
    "conversation_id": "12345",
    "response": "I'm doing well, thank you! How can I assist you today?"
}
```

## Installation and Deployment

For the infrastructure deployment on AWS, please refer to the [AWS Deployment Guide](aws/README.md). For Kubernetes setup and application deployment, see the [Kubernetes Deployment Guide](kubernetes/README.md).

## Scaling strategies for LLM workloads on EKS

It is important to keep in mind that running large language models (LLMs) in a Kubernetes environment such as Amazon EKS can introduce specific performance and scalability challenges. Here are some strategies you can consider to scale your GenAI application.

1. Migrate to an LLM provider such as Amazon Bedrock: Amazon Bedrock is a fully managed service that simplifies building and scaling generative AI applications using LLMs from multiple providers. By moving your LLM workloads to Amazon Bedrock, you can take advantage of scalable, optimized infrastructure without managing the underlying resources.
2. Using the required instances to run CUDA-based LLMs (for example, AWS g4dn instances) can be significantly more expensive than using a provider-hosted LLM such as Amazon Bedrock. In this example, a minimal CUDA instance costs about $0.526/hour, while a lightweight model like Nova Lite 2.0 (with better performance and benchmark results than Smoll) costs about $0.30 per million tokens, which can be much more cost-effective.
3. For conversational agents, provider-managed models are often the better choice. Today, provider models can handle more complex use cases such as file/document analysis, video, audio, and image understanding. Integration is usually simpler and initial setup is faster. In addition, provider models often outperform open-source models in benchmarks, resulting in a better end-user experience.
4. Instead of running a Kubernetes-based application, consider using a serverless service such as AWS Lambda, which can scale automatically based on demand and reduce operational costs. AWS Lambda is a serverless compute platform that runs your code in response to events and automatically manages the compute resources required to run your application. With AWS Lambda, you benefit from automatic scaling and pay only for execution time, which can be more economical than maintaining Kubernetes infrastructure for intermittent or variable workloads.
5. For conversational agents or assistants with this level of complexity, it is often better to use Amazon AgentCore Runtime. Combined with a provider model, this can improve development and delivery timelines by up to 3x.
