from groq import Groq

client = Groq()
prompt = input('Digite sua pergunta: ')

while prompt != 'fim':
    completion = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
          {
            "role": "user",
            "content": prompt
          }
        ],
        temperature=0.6, # 0 = menos criativo, 2 = mais criativo
        max_completion_tokens=4096,
        top_p=0.95,
        stream=True,
        stop=None
    )

    for chunk in completion:
        print(chunk.choices[0].delta.content or "", end="")

    print("\n");
    prompt = input('Digite sua pergunta:')