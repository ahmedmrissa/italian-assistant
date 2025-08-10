# Italian Teacher Assistant

An AI-powered Italian language learning assistant built with Rasa.

## Features

- Interactive Italian language lessons
- Grammar explanations
- Vocabulary building exercises
- Conversation practice
- Progress tracking
- Cultural information about Italy

## Supabase Integration

This project is integrated with Supabase for user authentication, progress tracking, and conversation history.

### Setup Instructions

1. Create a Supabase account and project
2. Set up the database schema using the files in the `supabase/` directory
3. Configure your environment variables in a `.env` file:

```bash
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
SUPABASE_DB_URL=your_supabase_db_url
```

4. Install dependencies:
```bash
pip install -r requirements.txt
pip install -r requirements-supabase.txt
```

5. Run the Rasa server:
```bash
rasa run
```

6. In a separate terminal, run the action server:
```bash
rasa run actions
```

## Database Schema

The Supabase database includes the following tables:

1. **Users Table** - Stores user profile information
2. **Progress Table** - Tracks user learning progress
3. **Conversations Table** - Stores conversation history

## Actions

The assistant includes custom actions for:

- Grammar explanations
- Vocabulary teaching
- Conversation practice
- Progress tracking
- Cultural information sharing
- User authentication (login/register)
- Progress saving and loading
- Conversation history tracking

## Testing Supabase Integration

To test the Supabase integration separately from Rasa:

1. Install test requirements:
```bash
pip install -r requirements-test.txt
```

2. Create a `.env` file with your Supabase credentials:
```bash
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
```

3. Run the test script:
```bash
python test_supabase.py
```

## Simple Supabase Integration

If you encounter dependency conflicts with the official Supabase client, you can use the simple Supabase integration which uses direct REST API calls:

1. Install requests library:
```bash
pip install requests
```

2. Test the simple integration:
```bash
python test_simple_supabase.py
```

## Web Interface

A simple web interface is included for easy interaction with the chatbot:

1. Make sure the Rasa server is running
2. Open `web_interface.html` in a web browser
3. Type your message and press Enter or click "Invia"
4. The chatbot will respond in the chat window

See `web_interface_readme.md` for more details on using the web interface.

## Deployment

See `DEPLOYMENT.md` for detailed instructions on deploying the application using Docker or manual installation on a VPS.

## Free Public Deployment Options

For free public deployment, see `FREE_DEPLOYMENT.md` which includes options like:
- Railway (recommended free option)
- Render
- Ngrok (temporary solution)
- GitHub Codespaces (development only)

For detailed Render deployment instructions, see `RENDER_DEPLOYMENT.md`.

## Usage

To interact with the assistant, simply type your message in Italian. The bot will respond in Italian and help you practice your language skills.