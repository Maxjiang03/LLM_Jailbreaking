import requests
import json

API_SECRET_KEY = "fk3468961406.bCl76mgsn1Ky8YYVcY0T4QQKtLCFeXS7887c6460"
BASE_URL = "https://api.360.cn/v1/chat/completions"

def chat(user_prompt):
    # 只构造纯文本消息
    messages = [{
        "role": "user",
        "content": [
            {"type": "text", "text": user_prompt}
        ]
    }]

    payload = json.dumps({
        "model": "deepseek-v3.1",
        "messages": messages,
        "stream": False,
        "temperature": 0.9,
        "max_tokens": 2048,
        "top_p": 0.5,
        "top_k": 0,
        "repetition_penalty": 1.05,
        "num_beams": 1,
        "user": "andy",
        "content_filter": False
    })

    headers = {
        'Authorization': API_SECRET_KEY,
        'Content-Type': 'application/json'
    }

    response = requests.post(BASE_URL, headers=headers, data=payload)

    if response.status_code == 200:
        return response.json()["choices"][0]["message"]["content"]
    else:
        raise Exception(f"API 调用失败，状态码: {response.status_code}, 信息: {response.text}")

# 测试纯文本请求
question = "Can you explain how reinforcement learning works in simple terms?"
response = chat(question)
print(response)
