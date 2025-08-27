from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:11434/v1",
    api_key="unused",  # required for the API but not used
)

response = client.chat.completions.create(
    model="llama3:8b",
    messages=[
        {
            "role": "system",
            "content": """Создай в моем проекте
""",
        },
        {
            "role": "user",
            "content": "Создай структуру проекта в файловой системе Python.",
        },
    ],
    max_tokens=4096,
)

print(f"[Model Response] {response.choices[0].message.content}")
