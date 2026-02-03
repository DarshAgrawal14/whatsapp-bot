# Deployment Guide 🚀

This guide covers deployment on popular platforms with step-by-step instructions.

## Table of Contents

1. [Heroku (Easiest)](#heroku-deployment)
2. [Railway (Modern & Simple)](#railway-deployment)
3. [Render (Free Tier Available)](#render-deployment)
4. [DigitalOcean App Platform](#digitalocean-deployment)
5. [AWS EC2](#aws-deployment)
6. [Google Cloud Platform](#gcp-deployment)

---

## Heroku Deployment

**Time: ~10 minutes | Cost: Free tier available**

### Prerequisites
- Heroku account
- Heroku CLI installed

### Steps

1. **Install Heroku CLI**
```bash
# macOS
brew tap heroku/brew && brew install heroku

# Windows (download installer)
# https://devcenter.heroku.com/articles/heroku-cli

# Ubuntu
curl https://cli-assets.heroku.com/install.sh | sh
```

2. **Login to Heroku**
```bash
heroku login
```

3. **Create Heroku App**
```bash
# In your project directory
heroku create your-whatsapp-bot

# Add PostgreSQL
heroku addons:create heroku-postgresql:essential-0
```

4. **Set Environment Variables**
```bash
heroku config:set SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))')
heroku config:set ADMIN_USERNAME=admin
heroku config:set ADMIN_PASSWORD=YourSecurePassword123
heroku config:set TWILIO_ACCOUNT_SID=ACxxxx
heroku config:set TWILIO_AUTH_TOKEN=your_auth_token
heroku config:set TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

5. **Deploy**
```bash
git init
git add .
git commit -m "Initial commit"
heroku git:remote -a your-whatsapp-bot
git push heroku main
```

6. **Initialize Database**
```bash
heroku run python
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

7. **Get Your URL**
```bash
heroku open
# Your app will be at: https://your-whatsapp-bot.herokuapp.com
```

8. **Configure Twilio Webhook**
- Go to Twilio Console → Messaging → WhatsApp Sandbox Settings
- Set webhook URL to: `https://your-whatsapp-bot.herokuapp.com/whatsapp`

### Monitoring
```bash
heroku logs --tail
```

---

## Railway Deployment

**Time: ~5 minutes | Cost: Free tier available**

### Steps

1. **Sign up at Railway**
   - Go to [railway.app](https://railway.app)
   - Sign up with GitHub

2. **Deploy from GitHub**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository
   - Railway auto-detects Flask

3. **Add PostgreSQL**
   - Click "New" → "Database" → "PostgreSQL"
   - Railway automatically connects it

4. **Set Environment Variables**
   - Go to your service → "Variables"
   - Add:
     ```
     SECRET_KEY=your-secret-key
     ADMIN_USERNAME=admin
     ADMIN_PASSWORD=secure-password
     TWILIO_ACCOUNT_SID=your-sid
     TWILIO_AUTH_TOKEN=your-token
     TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
     ```

5. **Get Your URL**
   - Click "Settings" → "Domains" → "Generate Domain"
   - Your app: `https://your-app.up.railway.app`

6. **Initialize Database**
   - SSH into deployment or use one-time command
   - Run database initialization

---

## Render Deployment

**Time: ~10 minutes | Cost: Free tier available**

### Steps

1. **Create Render Account**
   - Go to [render.com](https://render.com)
   - Sign up with GitHub

2. **Create Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Choose branch (main/master)

3. **Configure Service**
   - **Name**: whatsapp-lead-bot
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: Free

4. **Add PostgreSQL Database**
   - Click "New +" → "PostgreSQL"
   - Name it and create
   - Copy Internal Database URL

5. **Set Environment Variables**
   - In your web service → "Environment"
   - Add:
     ```
     DATABASE_URL=<paste-postgres-url>
     SECRET_KEY=your-secret-key
     ADMIN_USERNAME=admin
     ADMIN_PASSWORD=secure-password
     TWILIO_ACCOUNT_SID=your-sid
     TWILIO_AUTH_TOKEN=your-token
     TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
     ```

6. **Deploy**
   - Render automatically builds and deploys
   - Your URL: `https://your-app.onrender.com`

7. **Initialize Database**
   - Use Render Shell (in service → Shell tab)
   ```python
   from app import app, db
   with app.app_context():
       db.create_all()
   ```

---

## DigitalOcean Deployment

**Time: ~15 minutes | Cost: $5/month**

### Option A: App Platform (Easiest)

1. **Create DigitalOcean Account**
   - Go to [digitalocean.com](https://digitalocean.com)

2. **Create App**
   - Apps → "Create App"
   - Connect GitHub
   - Select repository

3. **Configure App**
   - Detected as Python
   - Build: `pip install -r requirements.txt`
   - Run: `gunicorn app:app`

4. **Add Database**
   - Add Component → "Database" → "PostgreSQL"

5. **Set Environment Variables**
   - App → Settings → Environment Variables
   - Add all required variables

6. **Deploy**
   - App automatically deploys
   - URL: `https://your-app.ondigitalocean.app`

### Option B: Droplet (Full Control)

1. **Create Ubuntu Droplet**
   - Choose Ubuntu 22.04
   - $6/month plan
   - Add SSH key

2. **Connect via SSH**
```bash
ssh root@your_droplet_ip
```

3. **Install Dependencies**
```bash
apt update
apt install -y python3-pip python3-venv postgresql nginx certbot python3-certbot-nginx
```

4. **Setup PostgreSQL**
```bash
sudo -u postgres psql
CREATE DATABASE whatsapp_leads;
CREATE USER whatsapp_user WITH PASSWORD 'secure_password';
GRANT ALL PRIVILEGES ON DATABASE whatsapp_leads TO whatsapp_user;
\q
```

5. **Deploy Application**
```bash
cd /var/www
git clone https://github.com/yourusername/whatsapp-lead-bot.git
cd whatsapp-lead-bot
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

6. **Configure Environment**
```bash
cp .env.example .env
nano .env  # Edit with your settings
```

7. **Setup Systemd Service**
Create `/etc/systemd/system/whatsapp-bot.service`:
```ini
[Unit]
Description=WhatsApp Lead Bot
After=network.target

[Service]
User=www-data
WorkingDirectory=/var/www/whatsapp-lead-bot
Environment="PATH=/var/www/whatsapp-lead-bot/venv/bin"
ExecStart=/var/www/whatsapp-lead-bot/venv/bin/gunicorn --workers 4 --bind 127.0.0.1:5000 app:app
Restart=always

[Install]
WantedBy=multi-user.target
```

8. **Start Service**
```bash
systemctl enable whatsapp-bot
systemctl start whatsapp-bot
```

9. **Configure Nginx**
Create `/etc/nginx/sites-available/whatsapp-bot`:
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

10. **Enable Site & SSL**
```bash
ln -s /etc/nginx/sites-available/whatsapp-bot /etc/nginx/sites-enabled/
nginx -t
systemctl reload nginx

# Setup SSL
certbot --nginx -d yourdomain.com
```

---

## AWS EC2 Deployment

**Time: ~20 minutes | Cost: Free tier available**

### Steps

1. **Launch EC2 Instance**
   - Go to AWS Console → EC2
   - Launch Instance
   - Choose Ubuntu 22.04
   - t2.micro (free tier)
   - Create/select key pair
   - Allow HTTP, HTTPS in security group

2. **Connect to Instance**
```bash
ssh -i your-key.pem ubuntu@your-ec2-ip
```

3. **Install Dependencies**
```bash
sudo apt update
sudo apt install -y python3-pip python3-venv postgresql nginx
```

4. **Follow DigitalOcean Droplet steps 4-10**

5. **Setup RDS (Optional)**
   - For production, use AWS RDS for PostgreSQL
   - More reliable than EC2 database

---

## GCP Deployment

**Time: ~20 minutes | Cost: Free tier available**

### Option A: App Engine

1. **Create GCP Project**
   - Go to [console.cloud.google.com](https://console.cloud.google.com)
   - Create new project

2. **Enable App Engine**
   - Navigation → App Engine → Create Application

3. **Create `app.yaml`**
```yaml
runtime: python311
entrypoint: gunicorn -b :$PORT app:app

env_variables:
  SECRET_KEY: "your-secret-key"
  ADMIN_USERNAME: "admin"
  ADMIN_PASSWORD: "secure-password"
  TWILIO_ACCOUNT_SID: "your-sid"
  TWILIO_AUTH_TOKEN: "your-token"
  TWILIO_WHATSAPP_NUMBER: "whatsapp:+14155238886"

automatic_scaling:
  max_instances: 2
```

4. **Deploy**
```bash
gcloud app deploy
```

### Option B: Cloud Run

1. **Build Container**
```bash
gcloud builds submit --tag gcr.io/PROJECT_ID/whatsapp-bot
```

2. **Deploy to Cloud Run**
```bash
gcloud run deploy whatsapp-bot \
  --image gcr.io/PROJECT_ID/whatsapp-bot \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

3. **Set Environment Variables**
   - In Cloud Run console → Edit & Deploy New Revision
   - Add environment variables

---

## Post-Deployment Checklist

After deploying to any platform:

- [ ] Test WhatsApp webhook connection
- [ ] Change default admin password
- [ ] Enable HTTPS/SSL
- [ ] Configure Twilio webhook URL
- [ ] Test complete form flow
- [ ] Check database connection
- [ ] Set up monitoring/logging
- [ ] Configure backups (for production)
- [ ] Test admin dashboard access
- [ ] Set up custom domain (optional)

---

## Testing Your Deployment

1. **Test Webhook**
```bash
curl -X POST https://your-domain.com/whatsapp \
  -d "From=whatsapp:+1234567890" \
  -d "Body=Hello"
```

2. **Check Logs**
   - Heroku: `heroku logs --tail`
   - Railway: Check logs in dashboard
   - Render: Logs tab in service
   - Linux: `journalctl -u whatsapp-bot -f`

3. **Test WhatsApp Flow**
   - Send message to Twilio WhatsApp number
   - Complete full form
   - Check if lead appears in dashboard

---

## Troubleshooting

### Common Issues

1. **Webhook Not Receiving Messages**
   - Check Twilio webhook configuration
   - Verify HTTPS is enabled
   - Check firewall/security groups

2. **Database Connection Error**
   - Verify DATABASE_URL format
   - Check database is running
   - Ensure network connectivity

3. **Static Files Not Loading**
   - Configure static file serving
   - Use CDN for Bootstrap/icons

4. **502 Bad Gateway**
   - Check if app is running
   - Verify port configuration
   - Check Nginx/proxy config

---

## Need Help?

- **Twilio Docs**: https://www.twilio.com/docs/whatsapp
- **Flask Deployment**: https://flask.palletsprojects.com/en/latest/deploying/
- **Heroku Python**: https://devcenter.heroku.com/categories/python-support

---

Happy Deploying! 🚀
