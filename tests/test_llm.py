from app.services.ai.llm import generate_response


response = generate_response(
    "Explain what is LLM in 1 sentence"
)

print(response)
