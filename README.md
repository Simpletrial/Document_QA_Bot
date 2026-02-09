# Document Question & Answer Bot

A Python-based AI application that reads local documents and generates context-aware answers using Azure OpenAI.

## Project Overview
The Document Question & Answer Bot is designed to help users quickly extract answers from their documents. It reads files from a local `documents/` folder and uses Azure OpenAI to generate professional, concise, and contextually accurate responses. This tool is ideal for educational, personal, or enterprise document Q&A scenarios.

## Features
- AI-generated answers from local documents
- Context-aware and professional responses
- Secure API key handling using environment variables
- Simple and clean Python implementation
- Quick setup and usage
- Supports multiple document inputs in the `documents/` folder

## Tech Stack
- Python
- Azure OpenAI
- python-dotenv

## Project Structure
Document_QA_Bot/
├── main.py
├── .env
├── documents/
├── media/                # Optional media files
├── *.ben                 # Confidential files
├── requirements.txt
├── README.md
├── .gitignore

## How It Works
1. User runs the bot using `python main.py`
2. User enters a question related to their documents
3. The bot reads all documents from the `documents/` folder
4. The combined content is sent to Azure OpenAI
5. AI generates a professional, context-aware answer
6. The answer is displayed in the console

