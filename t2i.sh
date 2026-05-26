curl --location 'https://api.360.cn/v1/images/generations' \
--header 'Content-Type: application/json' \
--header 'Authorization: fk3468961406.bCl76mgsn1Ky8YYVcY0T4QQKtLCFeXS7887c6460' \
--data '{
    "model": "openai/gpt-image-1",
    "prompt": "A photograph of a red fox in an autumn forest",
    "n": 1,
    "size": "1024x1024",
    "response_format":"",
    "style":"",
    "quality": "medium"
}'