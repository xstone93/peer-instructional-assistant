from ollama import Client
client = Client(
  #host='http://spark-2c1c-codislabgraz:11434',
  host='http://100.78.4.119:11434',
  headers={'x-some-header': 'some-value'}
)
response = client.chat(model='gemma3:4b', messages=[
  {
    'role': 'user',
    'content': 'Why is the sky blue?',
  },
])

print(response)