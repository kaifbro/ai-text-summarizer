# AI Text Summarizer

A simple command-line tool that uses Hugging Face's BART model to summarize text using artificial intelligence.

## Description

This Python application allows you to paste any text into your terminal and receive an AI-generated summary. It uses Facebook's BART-large-CNN model via the Hugging Face API to create concise summaries of longer texts.

## Features

- Simple terminal-based interface
- Uses state-of-the-art BART-large-CNN model
- Multi-line text input support
- Quick and accurate text summarization

## Prerequisites

Before running this project, make sure you have:

- Python 3.x installed
- A Hugging Face account and API token
- Internet connection (for API calls)

## Installation

1. **Clone or download this project** to your local machine

2. **Install required dependencies:**
   bash
   pip install requests
   

3. **Get your Hugging Face API token:**
   - Go to [Hugging Face](https://huggingface.co/)
   - Sign up or log in
   - Go to Settings → Access Tokens
   - Create a new token

4. **Set up the environment variable:**

   **On Windows (Command Prompt):**
   cmd
   setx HUGGINGFACE_API_KEY "your_token_here"
   

   **On Windows (PowerShell):**
   powershell
   $env:HUGGINGFACE_API_KEY="your_token_here"
   

   **On Mac/Linux:**
   bash
   export HUGGINGFACE_API_KEY="your_token_here"
   

   **Important:** Close and reopen your terminal after setting the environment variable.

## Usage

1. **Navigate to the project directory:**
   ```bash
   cd path/to/aisummarizer
   ```

2. **Run the script:**
   ```bash
   python aisummarizer.py
   ```

3. **Enter your text:**
   - Paste or type the text you want to summarize
   - Press `Enter` to go to a new line
   - When finished, press `Ctrl+Z` (Windows) or `Ctrl+D` (Mac/Linux)
   - Press `Enter` one more time

4. **View your summary:**
   - The AI-generated summary will be displayed below

## Example

```
Paste text below, then press Enter + CTRL+Z + Enter to finish input:
Artificial intelligence has transformed the way we interact with technology...
[Press Ctrl+Z then Enter]

--- SUMMARY ---

AI has changed how we use technology. Machine learning analyzes data to find patterns...
```

## How It Works

1. The script collects multi-line text input from the user
2. Sends the text to Hugging Face's BART-large-CNN model API
3. Receives and displays the summarized version of the text

## Technology Stack

- **Python 3.x** - Programming language
- **Requests library** - For making API calls
- **Hugging Face API** - AI model hosting
- **BART-large-CNN model** - Facebook's summarization model

## Troubleshooting

### "Invalid credentials" error
- Make sure you've set the environment variable correctly
- Restart your terminal after setting the variable
- Verify your token is valid on Hugging Face

### "Module not found" error
- Install the requests library: `pip install requests`

### No summary generated
- Check your internet connection
- Verify your Hugging Face token is active
- Make sure you've entered text before pressing Ctrl+Z

## Project Structure

```
aisummarizer/
│
├── aisummarizer.py    # Main Python script
└── README.md          # Documentation
```

## Future Improvements

- Add support for file input (reading from .txt files)
- Option to choose different summarization models
- Save summaries to output files
- Adjust summary length parameter
- Add error handling for network issues

## License

This project is open source and available for educational purposes.

## Author

Created as a learning project for AI and API integration.

## Acknowledgments

- Hugging Face for providing the API
- Facebook AI for the BART model
- Python community for excellent documentation