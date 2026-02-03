# WhatsApp Lead Collection Bot 🤖

A Flask-based WhatsApp chatbot that automates lead collection through conversational forms. Built with Twilio WhatsApp API, this bot guides users through a friendly conversation to collect contact information and stores it in a database with an admin dashboard for management.

## ✨ Features

- **Interactive WhatsApp Conversations**: Natural chat flow to collect user information
- **Multi-step Form**: Collects name, email, phone, company, and interest
- **Input Validation**: Email and phone number validation
- **Session Management**: Tracks user progress with timeout handling
- **Admin Dashboard**: Beautiful web interface to view and manage leads
- **Statistics & Analytics**: Real-time stats on lead collection
- **Export Functionality**: Download leads as CSV
- **Search & Filter**: Find and organize leads easily
- **Database Storage**: SQLite for development, PostgreSQL for production
- **Responsive Design**: Works on desktop and mobile

## 📋 Requirements

- Python 3.8+
- Twilio Account with WhatsApp API access
- PostgreSQL (production) or SQLite (development)

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/whatsapp-lead-bot.git
cd whatsapp-lead-bot
```

### 2. Set Up Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and add your credentials:

```env
SECRET_KEY=your-secret-key-here
ADMIN_USERNAME=admin
ADMIN_PASSWORD=your-secure-password

# Twilio Configuration
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

### 5. Initialize Database

```bash
python
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

### 6. Run the Application

```bash
python app.py
```

Visit `http://localhost:5000` to see the home page and `http://localhost:5000/dashboard` for the admin panel.

## 🔧 Twilio Setup

### 1. Create a Twilio Account

1. Go to [Twilio](https://www.twilio.com/try-twilio)
2. Sign up for a free account
3. Verify your phone number

### 2. Enable WhatsApp Sandbox

1. Go to **Messaging** > **Try it out** > **Send a WhatsApp message**
2. Follow instructions to join your WhatsApp sandbox
3. Send the join code to the Twilio WhatsApp number

### 3. Configure Webhook

1. In Twilio Console, go to **Messaging** > **Settings** > **WhatsApp Sandbox Settings**
2. Set **When a message comes in** to: `https://yourdomain.com/whatsapp`
3. Make sure HTTP POST is selected
4. Save configuration

### 4. Get Your Credentials

1. Go to Twilio Console Dashboard
2. Copy your **Account SID** and **Auth Token**
3. Add them to your `.env` file

## 📱 Testing Locally with ngrok

To test webhooks locally:

```bash
# Install ngrok
brew install ngrok  # macOS
# or download from https://ngrok.com/download

# Start your Flask app
python app.py

# In another terminal, start ngrok
ngrok http 5000

# Copy the HTTPS URL (e.g., https://abc123.ngrok.io)
# Use this URL in Twilio webhook settings: https://abc123.ngrok.io/whatsapp
```

## 🌐 Deployment Options

### Option 1: Heroku Deployment

```bash
# Install Heroku CLI
# Create Heroku app
heroku create your-app-name

# Add PostgreSQL
heroku addons:create heroku-postgresql:mini

# Set environment variables
heroku config:set SECRET_KEY=your-secret-key
heroku config:set ADMIN_USERNAME=admin
heroku config:set ADMIN_PASSWORD=secure-password
heroku config:set TWILIO_ACCOUNT_SID=your-sid
heroku config:set TWILIO_AUTH_TOKEN=your-token
heroku config:set TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886

# Deploy
git push heroku main

# Initialize database
heroku run python
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()

# Open app
heroku open
```

Update Twilio webhook to: `https://your-app-name.herokuapp.com/whatsapp`

### Option 2: Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

### Option 3: DigitalOcean/AWS/GCP

1. **Create a server** (Ubuntu 22.04 recommended)

2. **Install dependencies**:
```bash
sudo apt update
sudo apt install python3-pip python3-venv postgresql nginx
```

3. **Clone and setup**:
```bash
git clone https://github.com/yourusername/whatsapp-lead-bot.git
cd whatsapp-lead-bot
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

4. **Setup PostgreSQL**:
```bash
sudo -u postgres createdb whatsapp_leads
sudo -u postgres createuser -P whatsapp_user
```

5. **Configure environment**:
```bash
cp .env.example .env
nano .env  # Edit with your settings
```

6. **Run with Gunicorn**:
```bash
gunicorn --bind 0.0.0.0:5000 --workers 4 app:app
```

7. **Setup Nginx** (create `/etc/nginx/sites-available/whatsapp-bot`):
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

8. **Enable SSL with Let's Encrypt**:
```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com
```

9. **Setup as systemd service** (create `/etc/systemd/system/whatsapp-bot.service`):
```ini
[Unit]
Description=WhatsApp Lead Bot
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/whatsapp-lead-bot
Environment="PATH=/home/ubuntu/whatsapp-lead-bot/venv/bin"
ExecStart=/home/ubuntu/whatsapp-lead-bot/venv/bin/gunicorn --workers 4 --bind 0.0.0.0:5000 app:app

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable whatsapp-bot
sudo systemctl start whatsapp-bot
```

## 🎯 Usage

### For End Users (WhatsApp)

1. Send any message to your Twilio WhatsApp number
2. Bot will greet and ask for name
3. Provide email address
4. Provide phone number
5. Provide company name (or type 'skip')
6. Describe your interest
7. Receive confirmation

Commands:
- `restart` or `reset` - Start over

### For Admins (Dashboard)

1. Visit `https://yourdomain.com/login`
2. Login with admin credentials
3. View all leads in the dashboard
4. Search, filter, and sort leads
5. Export leads to CSV
6. Delete leads if needed
7. Click WhatsApp icon to chat with leads

## 📊 Dashboard Features

- **Real-time Statistics**: Total leads, today's leads
- **Search**: Find leads by any field
- **Filter**: Filter by interest category
- **Sort**: Sort by date or name
- **Export**: Download all leads as CSV
- **Direct Contact**: Click to WhatsApp or email leads
- **Delete**: Remove unwanted entries

## 🔒 Security

- Admin dashboard protected by authentication
- Session cookies are HTTP-only and secure
- CSRF protection enabled
- Environment variables for sensitive data
- Input validation and sanitization
- SQL injection protection via ORM

**Important**: Change default admin credentials in production!

## 🛠️ Customization

### Add More Fields

Edit `app.py` to add more steps:

```python
elif step == "new_field":
    active_sessions[user]["new_field"] = msg
    active_sessions[user]["step"] = "next_step"
    resp.message("Ask for next field:")
```

Update `models.py`:

```python
new_field = db.Column(db.String(100))
```

### Customize Messages

Edit the message text in `app.py`:

```python
resp.message("Your custom message here!")
```

### Change Theme

Edit `templates/base.html` to customize colors and styling.

## 📝 Project Structure

```
whatsapp-lead-bot/
├── app.py                 # Main application
├── models.py             # Database models
├── config.py             # Configuration
├── requirements.txt      # Python dependencies
├── Procfile             # Heroku config
├── Dockerfile           # Docker config
├── docker-compose.yml   # Docker Compose config
├── .env.example         # Environment template
├── .gitignore          # Git ignore rules
├── templates/          # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   └── dashboard.html
└── README.md
```

## 🐛 Troubleshooting

### Webhook Not Working

- Ensure your server is accessible via HTTPS
- Check Twilio webhook logs in console
- Verify webhook URL is correct
- Test with ngrok locally first

### Database Errors

- Ensure PostgreSQL is running
- Check DATABASE_URL format
- Run `db.create_all()` to initialize tables

### Session Issues

- Clear browser cookies
- Check SECRET_KEY is set
- Verify session timeout settings

## 📄 License

MIT License - feel free to use for personal or commercial projects.

## 🤝 Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## 📞 Support

For issues and questions:
- Open an issue on GitHub
- Email: your.email@example.com

## 🙏 Acknowledgments

- Built with Flask and Twilio
- Bootstrap for UI
- Icons by Bootstrap Icons

---

Made with ❤️ for automated lead collection
