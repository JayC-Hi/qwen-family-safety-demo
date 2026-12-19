# Qwen Family Safety Demo

A small open-source demo by **JayC** ([@JayC_Hi](https://x.com/JayC_Hi)), a Vietnamese creator in Kyoto, Japan.

## Why this exists

Vietnamese families living in Japan receive important documents in Japanese every week — city hall notices, school letters, insurance and tax mail. Missing one deadline can cost real money or legal trouble.

This demo uses **Qwen** (open-source AI) to turn a Japanese notice into a plain-Vietnamese summary with the three things that matter:

1. **What is this document?**
2. **What do I need to do?**
3. **What is the deadline, and what happens if I miss it?**

Part of a bigger mission: protecting family, money, and future with AI agents — explained in plain Vietnamese for the community.

## How to run

```bash
pip install openai
export DASHSCOPE_API_KEY="your-key-here"
python explain_notice.py notice.txt
```

`notice.txt` is any Japanese text you paste in (for example, text copied from a city hall letter). The script prints a Vietnamese summary.

> Privacy note: never paste documents containing your My Number, residence card number, or bank details into any AI tool. This demo is for general notices only.

## Roadmap

- [ ] Photo input (OCR) for paper letters
- [ ] Scam-message checker: paste a suspicious SMS/email, get a risk explanation in Vietnamese
- [ ] Deadline reminders extracted automatically

Building in public — follow along on X: [@JayC_Hi](https://x.com/JayC_Hi)
