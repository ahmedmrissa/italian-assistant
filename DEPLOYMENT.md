# Deployment Guide for Italian Teacher Assistant

This guide explains how to deploy the Italian Teacher Assistant chatbot to a hosting environment.

## Prerequisites

- Docker and Docker Compose installed
- A Supabase account and project
- Basic knowledge of Linux command line

## Option 1: Deploy using Docker (Recommended)

### Step 1: Set up the Supabase database

1. Create a Supabase account at https://supabase.io/
2. Create a new project
3. In the Supabase SQL editor, run the SQL queries from the `supabase/schema.sql` file
4. Set up authentication functions by running the SQL queries from the `supabase/auth_functions.sql` file
5. Note your Supabase URL and API key from the project settings

### Step 2: Configure environment variables

1. Create a `.env` file in the project root:
   ```bash
   cp .env.example .env
   ```

2. Update the `.env` file with your Supabase credentials:
   ```bash
   SUPABASE_URL=your_supabase_url
   SUPABASE_KEY=your_supabase_key
   SUPABASE_DB_URL=your_supabase_db_url
   ```

### Step 3: Deploy using Docker Compose

1. Build and start the services:
   ```bash
   docker-compose up -d
   ```

2. The services will be available at:
   - Rasa server: http://localhost:5005
   - Action server: http://localhost:5055

### Step 4: Access the web interface

Open `web_interface.html` in a web browser to interact with the chatbot.

## Option 2: Manual deployment on a VPS

### Step 1: Set up the hosting environment

1. Connect to your VPS via SSH:
   ```bash
   ssh username@your-server-ip
   ```

2. Update the system packages:
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

3. Install Python and pip:
   ```bash
   sudo apt install python3 python3-pip python3-venv -y
   ```

4. Install Git:
   ```bash
   sudo apt install git -y
   ```

5. Clone the repository:
   ```bash
   git clone https://github.com/your-username/italian-teacher-assistant.git
   cd italian-teacher-assistant
   ```

6. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

7. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-supabase.txt
   ```

### Step 2: Set up the Supabase database

1. Create a Supabase account at https://supabase.io/
2. Create a new project
3. In the Supabase SQL editor, run the SQL queries from the `supabase/schema.sql` file
4. Set up authentication functions by running the SQL queries from the `supabase/auth_functions.sql` file
5. Note your Supabase URL and API key from the project settings

### Step 3: Configure environment variables

1. Create a `.env` file in the project root:
   ```bash
   touch .env
   ```

2. Add your Supabase credentials to the `.env` file:
   ```bash
   SUPABASE_URL=your_supabase_url
   SUPABASE_KEY=your_supabase_key
   SUPABASE_DB_URL=your_supabase_db_url
   ```

### Step 4: Deploy the Rasa server

1. Start the Rasa server:
   ```bash
   source venv/bin/activate
   rasa run --model models/20250810-125053-stubborn-condenser.tar.gz --port 5005
   ```

2. To run the server in the background, you can use:
   ```bash
   nohup rasa run --model models/20250810-125053-stubborn-condenser.tar.gz --port 5005 > rasa.log 2>&1 &
   ```

### Step 5: Deploy the action server

1. In a new terminal, start the action server:
   ```bash
   source venv/bin/activate
   rasa run actions --port 5055
   ```

2. To run the action server in the background, you can use:
   ```bash
   nohup rasa run actions --port 5055 > actions.log 2>&1 &
   ```

### Step 6: Set up services for automatic startup

To ensure the servers start automatically after a reboot, you can create systemd service files.

1. Create a service file for the Rasa server:
   ```bash
   sudo nano /etc/systemd/system/rasa.service
   ```

2. Add the following content to the file:
   ```ini
   [Unit]
   Description=Rasa Server
   After=network.target

   [Service]
   Type=simple
   User=your-username
   WorkingDirectory=/path/to/italian-teacher-assistant
   ExecStart=/path/to/italian-teacher-assistant/venv/bin/rasa run --model models/20250810-125053-stubborn-condenser.tar.gz --port 5005
   Restart=always

   [Install]
   WantedBy=multi-user.target
   ```

3. Create a service file for the action server:
   ```bash
   sudo nano /etc/systemd/system/rasa-actions.service
   ```

4. Add the following content to the file:
   ```ini
   [Unit]
   Description=Rasa Action Server
   After=network.target

   [Service]
   Type=simple
   User=your-username
   WorkingDirectory=/path/to/italian-teacher-assistant
   ExecStart=/path/to/italian-teacher-assistant/venv/bin/rasa run actions --port 5055
   Restart=always

   [Install]
   WantedBy=multi-user.target
   ```

5. Enable and start the services:
   ```bash
   sudo systemctl enable rasa.service
   sudo systemctl enable rasa-actions.service
   sudo systemctl start rasa.service
   sudo systemctl start rasa-actions.service
   ```

### Step 7: Configure a reverse proxy (optional)

To access the chatbot via HTTPS, you can set up a reverse proxy with Nginx and Let's Encrypt.

1. Install Nginx:
   ```bash
   sudo apt install nginx -y
   ```

2. Create an Nginx configuration file:
   ```bash
   sudo nano /etc/nginx/sites-available/italian-teacher
   ```

3. Add the following content to the file:
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;

       location / {
           proxy_pass http://localhost:5005;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
       }
   }
   ```

4. Enable the site:
   ```bash
   sudo ln -s /etc/nginx/sites-available/italian-teacher /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl reload nginx
   ```

5. Install Certbot for Let's Encrypt:
   ```bash
   sudo apt install certbot python3-certbot-nginx -y
   ```

6. Obtain an SSL certificate:
   ```bash
   sudo certbot --nginx -d your-domain.com
   ```

## Testing the deployment

To test if the deployment is working correctly:

1. Send a test message to the chatbot:
   ```bash
   curl -X POST http://your-domain.com/webhooks/rest/webhook \
        -H "Content-Type: application/json" \
        -d '{"sender": "test", "message": "Ciao"}'
   ```

2. You should receive a response from the chatbot.

Alternatively, open `web_interface.html` in a web browser to interact with the chatbot through the web interface.

## Troubleshooting

If you encounter issues:

1. Check the logs:
   ```bash
   tail -f rasa.log
   tail -f actions.log
   ```

   For Docker deployments:
   ```bash
   docker-compose logs rasa
   docker-compose logs rasa-action-server
   ```

2. Verify that all services are running:
   ```bash
   sudo systemctl status rasa.service
   sudo systemctl status rasa-actions.service
   ```

   For Docker deployments:
   ```bash
   docker-compose ps
   ```

3. Check environment variables:
   ```bash
   cat .env
   ```

4. Ensure all dependencies are installed:
   ```bash
   pip list