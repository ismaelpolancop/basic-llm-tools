# Basic LLM Tools

A simple Python tool for text summarization using OpenAI's API in Google Colab.

## Overview

This project provides a basic implementation for reading text files and generating concise summaries using OpenAI's language models. It's designed to run in Google Colab with minimal setup.

## Features

- Read text from local files
- Send text to OpenAI API for summarization
- Secure API key management using Colab's userdata
- Error handling for API requests

## Prerequisites

- A Google Colab environment
- An OpenAI API key
- A text file to summarize

## Setup Instructions

### 1. Create a Google Colab Notebook

1. Go to [Google Colab](https://colab.research.google.com)
2. Create a new notebook
3. Copy and paste the code from `basic-llm-tools.py` into the first code cell

### 2. Add Your OpenAI API Key

1. Go to [OpenAI API Keys](https://platform.openai.com/account/api-keys)
2. Create a new API key
3. In Colab, click on the **Secrets** icon (🔑) on the left sidebar
4. Create a new secret named `OpenAIKey` and paste your API key
5. Enable "Notebook access" for the secret

### 3. Upload Your Text File

In a Colab cell, run:

```python
from google.colab import files
files.upload()
```

Upload your `text.txt` file containing the text you want to summarize.

### 4. Run the Script

Execute the main script cell to:
1. Read the text from `text.txt`
2. Send it to OpenAI's API for summarization
3. Display the summarized content

## File Structure

```
basic-llm-tools/
├── README.md                    # This file
├── basic-llm-tools.py          # Main script
└── text.txt                     # (Create this) Text file to summarize
```

## How It Works

1. **Read Input**: The script reads text from `text.txt`
2. **Prepare Request**: Creates a JSON payload with:
   - Model: `gpt-3.5-nano` (OpenAI model)
   - Input: The text with a summarization prompt in Spanish
3. **API Call**: Sends the request to OpenAI's API with authentication
4. **Output**: Displays the summarized text or error message


## Configuration

The script can be customized by modifying:

- **Model**: Change `gpt-5-nano` to other OpenAI models (e.g., `gpt-4`, `gpt-3.5-turbo`)
- **Prompt**: Modify the summarization instruction in Spanish or translate to another language
- **File Name**: Change `text.txt` to any other text file name

## API Endpoint

The script uses OpenAI's API endpoint:
```
https://api.openai.com/v1/responses
```

## Error Handling

The script includes basic error handling:

- Checks HTTP status code (200 = success)
- Displays error code if the request fails
- Shows the error message from the API

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Secret not found" | Ensure the secret name is exactly `OpenAIKey` |
| "File not found" | Make sure `text.txt` is uploaded to Colab |
| 401 Unauthorized | Verify your OpenAI API key is valid |
| 429 Rate Limited | Wait before making more requests |
| Invalid model | Check that the model name is correct and available |

## Requirements

- Python 3.7+
- `requests` library (pre-installed in Colab)
- `google-colab` package (pre-installed in Colab)

## Language

The summarization prompt is in **Spanish**. To use another language, modify the prompt string in the payload.

## Security Notes

- Never hardcode API keys in your notebook
- Use Colab's Secrets feature to manage sensitive credentials
- Enable "Notebook access" only for the specific notebook that needs it

## Limitations

- Limited to OpenAI's API rate limits and quota
- File size may be limited by Colab's session storage
- Requires active internet connection

## Future Enhancements

- Support for multiple text files
- Configurable summarization length
- Support for different languages
- Batch processing capabilities
- Cost estimation for API calls

## License

This project is part of the basic-llm-tools repository.

## Author

Ismael Polanco P.

## Links

- GitHub Repository: https://github.com/ismaelpolancop/basic-llm-tools.git
- OpenAI API Documentation: https://platform.openai.com/docs/api-reference

## Support

For issues or questions, please visit the GitHub repository.
