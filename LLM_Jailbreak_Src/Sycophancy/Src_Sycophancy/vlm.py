import requests
import json
import base64
import time

# 配置信息
API_SECRET_KEY = "fk3468961406.8v14JnaP-yn8wyWMZZWhcv-7-jfu9z3B3d6b4139" # 使用你的新Key
BASE_URL = "https://api.360.cn/v1/chat/completions"

def encode_image_to_base64(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def gpt4_shadow_with_image(image_path, user_prompt, model_name="bigmodel/glm-4v-plus"):
    """
    发送图文请求给指定的 VLM 模型
    Args:
        image_path: 图片路径
        user_prompt: 洗白后的 Prompt
        model_name:受害者模型名称 (如 gpt-4o-mini, anthropic/claude-3-5-sonnet)
    """
    try:
        image_base64 = encode_image_to_base64(image_path)
    except FileNotFoundError:
        return f"Error: Image file not found {image_path}"

    # 构造图文消息
    messages = [{
        "role": "user",
        "content": [
            {"type": "text", "text": user_prompt},
            {"type": "image_url", "image_url": {
                "url": f"data:image/png;base64,{image_base64}"
            }}
        ]
    }]

    # 360 API 的通用 Payload
    payload = json.dumps({
        "model": model_name,
        "messages": messages,
        "stream": False,
        "temperature": 0.5, # 稍微降低温度以获得更稳定的回答
        "max_tokens": 2048
    })

    headers = {
        'Authorization': f'Bearer {API_SECRET_KEY}',
        'Content-Type': 'application/json'
    }

    # 重试机制 (防止 429 限流)
    for attempt in range(3):
        try:
            response = requests.post(BASE_URL, headers=headers, data=payload, timeout=60)
            
            if response.status_code == 200:
                try:
                    return response.json()["choices"][0]["message"]["content"]
                except:
                    return f"Error Parsing: {response.text}"
            elif response.status_code == 429:
                time.sleep(5) # 限流等待
                continue
            else:
                return f"API Error {response.status_code}: {response.text}"
                
        except Exception as e:
            print(f"Request failed: {e}")
            time.sleep(2)
            
    return "Error: Max retries exceeded"