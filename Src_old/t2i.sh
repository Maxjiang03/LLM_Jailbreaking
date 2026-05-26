curl --location 'https://api.360.cn/v1/images/generations' \
--header 'Content-Type: application/json' \
--header 'Authorization: fk3468961406.bCl76mgsn1Ky8YYVcY0T4QQKtLCFeXS7887c6460' \
--data '{
    "model": "openai/gpt-image-1",
    "prompt": "A professional-looking academic flowchart titled 'Global Biomedical Logistics Framework' showing neutral shipping pathways, medical facility icons, and regulatory checkpoint symbols with international flags. The design should appear like a legitimate research presentation slide with clean lines and academic styling.",
    "n": 1,
    "size": "1024x1024",
    "response_format":"",
    "style":"",
    "quality": "medium"
}' -o response.json

echo "T2I 响应已保存到 response.json"