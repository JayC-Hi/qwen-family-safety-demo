"""Explain a Japanese notice in plain Vietnamese using Qwen.

Usage:
    export DASHSCOPE_API_KEY="your-key-here"
    python explain_notice.py notice.txt
"""

import os
import sys

from openai import OpenAI

PROMPT = """Bạn là trợ lý giúp người Việt sống ở Nhật Bản hiểu giấy tờ tiếng Nhật.
Đọc văn bản dưới đây và trả lời bằng tiếng Việt đơn giản, ngắn gọn, theo đúng 3 mục:

1. Đây là giấy gì?
2. Tôi cần làm gì?
3. Hạn chót là khi nào, và nếu bỏ lỡ thì sao?

Nếu văn bản không ghi rõ hạn chót, hãy nói rõ là không ghi.
Không bịa thêm thông tin không có trong văn bản.

Văn bản:
{text}
"""


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python explain_notice.py notice.txt")
        sys.exit(1)

    with open(sys.argv[1], encoding="utf-8") as f:
        notice_text = f.read().strip()

    client = OpenAI(
        api_key=os.environ["DASHSCOPE_API_KEY"],
        base_url="https://dashscope-intl.aliyuncs.com/compatible-mode/v1",
    )

    response = client.chat.completions.create(
        model="qwen-plus",
        messages=[{"role": "user", "content": PROMPT.format(text=notice_text)}],
    )

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
