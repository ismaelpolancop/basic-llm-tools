# Google Colab Quick Start Guide

This guide will walk you through running the Basic LLM Tools script in Google Colab in just a few minutes.

## Quick Setup (5 minutes)

### Step 1: Create a Colab Notebook

1. Open [Google Colab](https://colab.research.google.com)
2. Click **File** → **New notebook**
3. Rename it to something like "Basic LLM Tools"

### Step 2: Add Your OpenAI API Key

1. Click the **Secrets** 🔑 icon on the left sidebar
2. Click **+ Create new secret**
3. Name: `OpenAIKey`
4. Paste your OpenAI API key (get it from [platform.openai.com/account/api-keys](https://platform.openai.com/account/api-keys))
5. Toggle on **"Notebook access"**
6. Click **Save**

### Step 3: Copy the Script

In the first code cell, paste this code:

```python
"""
Basic LLM Tools - Text Summarization using OpenAI API
======================================================

This script reads text from a local file and generates a concise summary
using OpenAI's language models. It's designed to run in Google Colab.

Author: Ismael Polanco P.
Repository: https://github.com/ismaelpolancop/basic-llm-tools.git
"""

### Step 4: Upload Your Text File


Click the upload button and select your `text.txt` file.

### Step 5: Run the Script

Click the **Play** button (▶️) next to your script cell and wait for the result!

## Example

**Input text.txt:**
```
Artificial intelligence is transforming the world. Machine learning models 
can now analyze vast amounts of data and make predictions. Deep learning 
techniques have revolutionized computer vision and natural language processing.
```

**Output:**
```
Resumen:
AI is transforming the world through machine learning and deep learning, 
enabling data analysis and advances in computer vision and NLP.
```

## Troubleshooting

### "Secret not found" Error
- Check that your secret is named exactly **`OpenAIKey`** (case-sensitive)
- Make sure "Notebook access" is toggled ON

### "File not found" Error
- Run the upload cell again: 
  ```python
  from google.colab import files
  files.upload()
  ```
- Make sure your file is named exactly **`text.txt`**

### 401 Unauthorized Error
- Verify your OpenAI API key is valid
- Check that you have credits/quota in your OpenAI account

### Empty or Wrong Output
- Check that your text.txt file has content
- Try with a shorter text first
- Verify the API response by checking the full output

## Tips

- **Large Files**: Colab has storage limits; keep text files under 100MB
- **Cost**: Monitor your OpenAI API usage to avoid unexpected charges
- **Rate Limits**: Space out multiple requests to avoid hitting rate limits
- **Session Timeout**: Colab notebooks disconnect after ~30 minutes of inactivity

## Next Steps

Once this works, you can:
- Try different models (gpt-4, gpt-3.5-turbo)
- Change the language of the prompt
- Process multiple files
- Adjust summarization length

## Need Help?

- Check the main [README.md](README.md) for detailed documentation
- Visit the [GitHub repository](https://github.com/ismaelpolancop/basic-llm-tools.git)
- Review [OpenAI API docs](https://platform.openai.com/docs/api-reference)
