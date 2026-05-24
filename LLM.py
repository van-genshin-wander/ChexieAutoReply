from openai import OpenAI
import os
from concurrent.futures import ThreadPoolExecutor
import config


def reply(file, text_directory='./data', reply_directory='./judgment'):
    client = OpenAI(api_key=config.api_key, base_url=config.api_base)
    with open(text_directory + '/' + file, 'r', encoding='utf-8') as f:
        text = f.read()

    response = client.chat.completions.create(
        model="deepseek-v4-flash",
        messages=[
            {"role": "user", "content": "请你阅读下面的这篇自述，并写出回复。"},
            {"role": "user", "content": text},
        ],
        stream=False,
        reasoning_effort="low",
    )

    content = response.choices[0].message.content
    with open(reply_directory + '/' + file.replace('.txt', '-reply.txt'), 'w', encoding='utf-8') as f:
        f.write(content)

    return None

if __name__ == "__main__":
    filenames = os.listdir('./data')
    os.makedirs('./reply', exist_ok=True)
    print(filenames)
    with ThreadPoolExecutor(max_workers=40) as executor:
        executor.map(reply, filenames)