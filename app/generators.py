from openai import AsyncOpenAI
from config import AI_TOKEN
import re


client = AsyncOpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=AI_TOKEN
)

async def ai_generate(text:str):
    completion = await client.chat.completions.create(
      extra_headers={
        "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
        "X-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai.
      },
      extra_body={},
      model="deepseek/deepseek-chat-v3-0324",
      messages=[
        {
          "role": "user",
          f"content":text
        }
      ]
    )
    return {'response' : completion.choices[0].message.content, 'usage': completion.usage.total_tokens}

#Wrong
async def gpt_image(prompt: str):
  try:
    completion = await client.chat.completions.create(
      model="stability-ai/sdxl",
      messages=[
        {"role": "user", "content": f"Generate an image based on this prompt: {prompt}"}
      ]
    )
    content = completion.choices[0].message.content

    # Пытаемся извлечь ссылку на изображение
    url_match = re.search(r'(https?://\S+)', content)
    if url_match:
      return {"response": url_match.group(1)}
    return {"response": "Image generated but no URL found in the response."}
  except Exception as e:
    return {"response": f"Failed to generate image: {str(e)}"}