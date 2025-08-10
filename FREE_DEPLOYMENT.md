# Free Public Deployment Options for Italian Teacher Assistant

This guide explains how to deploy the Italian Teacher Assistant chatbot using free hosting services.

## Option 1: Railway (Recommended Free Option)

Railway is a cloud platform that offers a generous free tier suitable for small applications like this chatbot.

### Prerequisites

- A GitHub account
- A Railway account (railway.app)

### Steps

1. **Prepare the repository**
   - Ensure your code is in a GitHub repository
   - The repository should include all necessary files (Dockerfile, docker-compose.yml, etc.)
   - A `railway.json` file is included for easier configuration

2. **Create Railway project**
   - Go to railway.app and sign up/sign in
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

3. **Configure environment variables**
   - In the Railway dashboard, go to your project settings
   - Add environment variables:
     - `SUPABASE_URL` - Your Supabase project URL
     - `SUPABASE_KEY` - Your Supabase API key
     - `SUPABASE_DB_URL` - Your Supabase database URL

4. **Deploy**
   - Railway will automatically detect the Dockerfile and build the application
   - The app will be deployed with a temporary URL like `your-app.up.railway.app`

5. **Custom domain (optional)**
   - You can add a custom domain in the Railway dashboard
   - Free custom domains are available with Railway

### Limitations

- Free tier includes:
  - $5 credit per month
  - 512 MB RAM
  - 1 GB disk space
  - Sleep after 12 hours of inactivity (for free tier)

## Option 2: Render

Render is another platform that offers free web service hosting.

### Prerequisites

- A GitHub or GitLab account
- A Render account (render.com)

### Steps

1. **Prepare the repository**
   - Ensure your code is in a GitHub/GitLab repository
   - A `render.yaml` file is included for easier configuration:

```yaml
services:
  - type: web
    name: italian-teacher-assistant
    env: docker
    plan: free
    dockerfilePath: Dockerfile
    envVars:
      - key: SUPABASE_URL
        sync: false
      - key: SUPABASE_KEY
        sync: false
      - key: SUPABASE_DB_URL
        sync: false
```

2. **Create Render project**
   - Go to render.com and sign up/sign in
   - Click "New Web Service"
   - Connect your GitHub/GitLab account
   - Choose your repository

3. **Configure environment variables**
   - In the Render dashboard, go to your service settings
   - Add environment variables:
     - `SUPABASE_URL` - Your Supabase project URL
     - `SUPABASE_KEY` - Your Supabase API key
     - `SUPABASE_DB_URL` - Your Supabase database URL

4. **Deploy**
   - Render will automatically build and deploy your application
   - The app will be deployed with a URL like `italian-teacher-assistant.onrender.com`

### For detailed Render deployment instructions, see RENDER_DEPLOYMENT.md

### Limitations

- Free tier includes:
  - Web services sleep after 15 minutes of inactivity
  - 512 MB RAM
  - 1 GB disk space

## Option 3: Ngrok (Temporary Solution)

Ngrok provides a way to expose your local development server to the internet temporarily.

### Prerequisites

- Ngrok account (ngrok.com)
- Ngrok installed locally

### Steps

1. **Install Ngrok**
   ```bash
   # Download from https://ngrok.com/download
   # Or install via package manager
   ```

2. **Start your local servers**
   ```bash
   # Make sure your Rasa server is running on port 5005
   # Make sure your action server is running on port 5055
   ```

3. **Expose to the internet**
   ```bash
   # Expose Rasa server
   ngrok http 5005
   
   # In a separate terminal, expose action server
   ngrok http 5055
   ```

4. **Use the public URLs**
   - Ngrok will provide public URLs that forward to your local servers
   - These URLs will be displayed in the ngrok terminal output
   - The URLs will look like: `https://abcd1234.ngrok.io`

### Limitations

- Free tier includes:
  - 40 connections per minute
  - 16 hours of usage per month
  - Random URLs that change each time you restart ngrok
  - Not suitable for production use

## Option 4: GitHub Codespaces (Development Only)

GitHub Codespaces provides a cloud-based development environment that can be used for testing and development.

### Prerequisites

- GitHub account with Codespaces access
- Repository with a devcontainer configuration

### Steps

1. **Set up devcontainer**
   - Create a `.devcontainer/devcontainer.json` file in your repository:

```json
{
  "name": "Italian Teacher Assistant",
  "dockerFile": "Dockerfile",
  "forwardPorts": [5005, 5055],
  "portsAttributes": {
    "5005": {
      "label": "Rasa Server",
      "onAutoForward": "notify"
    },
    "5055": {
      "label": "Action Server",
      "onAutoForward": "notify"
    }
  },
  "postCreateCommand": "pip install -r requirements.txt && pip install -r requirements-supabase.txt",
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python"
      ]
    }
  }
}
```

2. **Create Codespace**
   - Go to your repository on GitHub
   - Click "Code" → "Codespaces" → "New codespace"
   - GitHub will create a cloud-based development environment

3. **Run the application**
   - In the Codespace terminal, start your servers:
     ```bash
     rasa run --model models/20250810-125053-stubborn-condenser.tar.gz
     # In a separate terminal:
     rasa run actions
     ```

4. **Access the application**
   - GitHub will automatically forward ports 5005 and 5055
   - You can access the application through the forwarded ports

### Limitations

- Free tier includes:
  - 60 hours per month for personal accounts
  - 4-core machine with 8GB RAM
  - 32GB storage
  - Only suitable for development and testing, not production

## Recommendation

For a permanent free solution, Railway or Render are the best options as they provide continuous hosting with minimal cost. For temporary testing or demonstrations, Ngrok works well. GitHub Codespaces is excellent for development and testing but not suitable for production use.