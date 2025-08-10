# Web Interface for Italian Teacher Assistant

This is a simple web interface for interacting with the Italian Teacher Assistant chatbot.

## How to Use

1. Make sure the Rasa server is running on http://localhost:5005
2. Open `web_interface.html` in a web browser
3. Type your message in the input field and press "Invia" or hit Enter
4. The chatbot will respond in the chat window

## Features

- Real-time chat interface
- Support for text and image responses from the chatbot
- Responsive design that works on desktop and mobile devices
- Easy to use with a clean, intuitive interface

## Requirements

- A modern web browser (Chrome, Firefox, Safari, Edge)
- The Italian Teacher Assistant Rasa server running on port 5005

## Troubleshooting

If you're having issues with the web interface:

1. Make sure the Rasa server is running:
   ```bash
   curl http://localhost:5005
   ```
   You should see a response like "Hello from Rasa: 3.6.21"

2. Check that your browser is not blocking requests to localhost (some browsers have security restrictions)

3. If you're hosting the web interface on a different server than the Rasa server, you may need to configure CORS settings on the Rasa server or use a reverse proxy

4. Make sure there are no firewall rules blocking access to port 5005