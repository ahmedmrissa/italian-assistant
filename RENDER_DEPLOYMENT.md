# Deploying Italian Teacher Assistant to Render.com

This guide provides step-by-step instructions for deploying the Italian Teacher Assistant chatbot to Render.com.

## Prerequisites

1. A GitHub or GitLab account
2. A Render.com account
3. A Supabase account with a project already set up

## Step 1: Prepare Your Repository

1. **Ensure your code is in a GitHub or GitLab repository**
   - If you haven't already, push your code to a GitHub or GitLab repository
   - Make sure the repository includes all necessary files:
     - `Dockerfile`
     - `render.yaml` (we've already created this)
     - `requirements.txt`
     - `requirements-supabase.txt`
     - Your model files in the `models/` directory
     - Your data files in the `data/` directory
     - Your actions in the `actions/` directory

2. **Verify the repository structure**
   Your repository should look something like this:
   ```
   italian-teacher-assistant/
   ├── Dockerfile
   ├── render.yaml
   ├── requirements.txt
   ├── requirements-supabase.txt
   ├── README.md
   ├── models/
   │   └── 20250810-125053-stubborn-condenser.tar.gz
   ├── data/
   │   ├── nlu.yml
   │   ├── stories.yml
   │   └── rules.yml
   ├── actions/
   │   ├── __init__.py
   │   └── actions.py
   └── ...
   ```

## Step 2: Set Up Supabase

1. **Create a Supabase project** (if you haven't already)
   - Go to https://supabase.io and create an account
   - Create a new project for the Italian Teacher Assistant

2. **Set up the database schema**
   - In the Supabase SQL editor, run the SQL queries from the `supabase/schema.sql` file
   - Set up authentication functions by running the SQL queries from the `supabase/auth_functions.sql` file

3. **Get your Supabase credentials**
   - Note your Supabase URL and API key from the project settings
   - You'll need these for the Render deployment

## Step 3: Deploy to Render

1. **Sign up for Render**
   - Go to https://render.com and sign up for an account
   - Verify your email address

2. **Create a new web service**
   - Click "New" → "Web Service"
   - Connect your GitHub or GitLab account
   - Choose your repository

3. **Configure the web service**
   - **Name**: Give your service a name (e.g., "italian-teacher-assistant")
   - **Branch**: Select the branch you want to deploy (usually "main" or "master")
   - **Root Directory**: Leave this as "/"
   - **Environment**: Select "Docker"
   - **Dockerfile Path**: Leave as "Dockerfile" (should auto-detect)
   - **Plan**: Select "Free"

4. **Add environment variables**
   - In the "Environment Variables" section, add the following:
     - `SUPABASE_URL` - Your Supabase project URL
     - `SUPABASE_KEY` - Your Supabase API key
     - `SUPABASE_DB_URL` - Your Supabase database URL

   To add environment variables:
   - Click "Advanced" to expand advanced settings
   - Scroll down to "Environment Variables"
   - Click "Add Environment Variable" for each variable

5. **Deploy the service**
   - Click "Create Web Service"
   - Render will start building and deploying your application
   - This process may take several minutes as Render builds the Docker image

## Step 4: Configure the Docker Compose Setup

Since our application consists of two services (Rasa server and action server), we need to modify our approach for Render. Render doesn't directly support docker-compose.yml, so we'll need to create separate services.

1. **Create two separate web services:**

   **Rasa Server Service:**
   - Name: italian-teacher-assistant-rasa
   - Environment: Docker
   - Dockerfile Path: Dockerfile
   - Build Command: (leave empty)
   - Start Command: rasa run --model models/20250810-125053-stubborn-condenser.tar.gz --port 10000 --host 0.0.0.0
   - Plan: Free

   **Action Server Service:**
   - Name: italian-teacher-assistant-actions
   - Environment: Docker
   - Dockerfile Path: Dockerfile
   - Build Command: (leave empty)
   - Start Command: rasa run actions --port 10001 --host 0.0.0.0
   - Plan: Free

2. **Set environment variables for both services:**
   - Add the same Supabase environment variables to both services:
     - `SUPABASE_URL` - Your Supabase project URL
     - `SUPABASE_KEY` - Your Supabase API key
     - `SUPABASE_DB_URL` - Your Supabase database URL

## Step 5: Update Endpoints Configuration

Since we're deploying to Render with different ports, we need to update the `endpoints.yml` file:

```yaml
action_endpoint:
  url: "https://italian-teacher-assistant-actions.onrender.com/webhook"

tracker_store:
  type: SQL
  dialect: "postgresql"
  url: ${SUPABASE_DB_URL}
```

Note: Replace `italian-teacher-assistant-actions` with your actual action server service name.

## Step 6: Update DNS and Domain (Optional)

1. **Add a custom domain** (optional)
   - In the Render dashboard, go to your web service
   - Click "Settings" → "Custom Domains"
   - Follow the instructions to add your custom domain

2. **SSL Certificate**
   - Render automatically provides SSL certificates for custom domains
   - For the default Render URLs, SSL is already enabled

## Step 7: Test the Deployment

1. **Check deployment status**
   - In the Render dashboard, check that both services are deployed successfully
   - The status should show "Live" for both services

2. **Test the chatbot**
   - Use the Rasa server URL to test the chatbot:
     ```bash
     curl -X POST https://italian-teacher-assistant-rasa.onrender.com/webhooks/rest/webhook \
          -H "Content-Type: application/json" \
          -d '{"sender": "test", "message": "Ciao"}'
     ```

3. **Monitor logs**
   - In the Render dashboard, you can view logs for each service
   - This is helpful for troubleshooting any issues

## Troubleshooting

### Common Issues and Solutions

1. **Build failures**
   - Check the build logs in the Render dashboard
   - Ensure all dependencies in `requirements.txt` and `requirements-supabase.txt` can be installed
   - Make sure your `Dockerfile` is correctly configured

2. **Service not responding**
   - Check that both services are running
   - Verify environment variables are correctly set
   - Check the logs for any error messages

3. **Supabase connection issues**
   - Verify your Supabase URL and API key are correct
   - Ensure your Supabase database allows connections from Render's IP addresses
   - Check that the database schema is properly set up

4. **Port issues**
   - Render free tier services sleep after 15 minutes of inactivity
   - The first request after sleep may take longer to respond

## Limitations of Render Free Tier

- Services sleep after 15 minutes of inactivity
- 512 MB RAM per service
- 1 GB disk space per service
- No custom domains on the free tier (available with paid plans)

## Next Steps

1. **Monitor usage**
   - Keep an eye on your resource usage in the Render dashboard
   - Consider upgrading to a paid plan if you exceed free tier limits

2. **Set up monitoring**
   - Use Render's built-in monitoring tools
   - Consider setting up external monitoring services

3. **Optimize performance**
   - Monitor response times and optimize as needed
   - Consider caching strategies for better performance

Your Italian Teacher Assistant chatbot should now be successfully deployed and accessible on Render.com!