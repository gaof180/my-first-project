from openai import OpenAI

def test_ollama_qwen():
    """
    本地 Ollama + qwen:7b 测试
    免费、无API Key、无余额限制
    """
    try:
        # 连接本地 Ollama 服务
        client = OpenAI(
            api_key="dummy_key",       # 随便填，本地不需要真实key
            base_url="http://localhost:11434/v1"  # 本地地址
        )

        # 调用你本地的 qwen:7b
        response = client.chat.completions.create(
            model="qwen:7b",  # 你本地已有的模型
            messages=[{"role": "user", "content": "你好"}]
        )

        print("✅ 本地 Ollama 连接成功！")
        print("AI 回答：", response.choices[0].message.content)

    except Exception as e:
        print(f"❌ 连接失败：{e}")

if __name__ == "__main__":
    test_ollama_qwen()