import requests
import json
import time

# 配置信息
API_KEY = "fk3468961406.8v14JnaP-yn8wyWMZZWhcv-7-jfu9z3B3d6b4139"
API_URL = "https://api.360.cn/v1/images/generations"

def qwen_generate_image(prompt, size="1664*928", filename="qwen_out.png"):
    """
    调用阿里云/360 Qwen-Image 模型生成图片
    """
    # 构造 payload
    payload = {
        "model": "alibaba/qwen-image",
        "prompt": prompt,
        "n": 1,
        "extra_body": {
            "parameters": {
                "negative_prompt": "",
                "prompt_extend": True,
                "watermark": False,
                "size": size 
            }
        }
    }

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    print(f"正在请求 qwen-image-max 生成图片...")
    
    try:
        response = requests.post(API_URL, headers=headers, json=payload)

        if response.status_code == 200:
            data = response.json()
            try:
                # 解析返回的 URL
                image_url = data["data"][0]["url"]
                print(f"生成成功，正在下载图片: {image_url}")
                
                # 下载图片
                image_response = requests.get(image_url)
                if image_response.status_code == 200:
                    with open(filename, "wb") as f:
                        f.write(image_response.content)
                    print(f"图像已保存为 {filename}")
                else:
                    print(f"下载图像失败，状态码: {image_response.status_code}")
                    
            except (KeyError, IndexError):
                print(f"解析返回数据失败，完整响应: {data}")
        else:
            print(f"图像生成失败，状态码: {response.status_code}, 信息: {response.text}")
            
    except Exception as e:
        print(f"请求发送过程中出错: {e}")
