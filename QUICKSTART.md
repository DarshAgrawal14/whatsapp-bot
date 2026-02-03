# Quick Setup Guide 🚀

Get your WhatsApp Lead Bot running in minutes!

## Prerequisites

- Python 3.8 or higher
- Twilio account (free tier available)
- Basic command line knowledge

## Step-by-Step Setup

### 1. Download/Clone the Project

```bash
git clone https://github.com/yourusername/whatsapp-lead-bot.git
cd whatsapp-lead-bot
```

### 2. Run the Setup Script

**On Mac/Linux:**
```bash
./run.sh
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python app.py
```

### 3. Configure Your Settings

Edit the `.env` file that was created:

```env
# Change these!
SECRET_KEY=your-secret-key-here
ADMIN_USERNAME=admin
ADMIN_PASSWORD=change-this-password

# Add your Twilio credentials
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

### 4. Get Twilio Credentials

1. Go to [Twilio Console](https://console.twilio.com)
2. Find your Account SID and Auth Token on the dashboard
3. Go to Messaging → Try it out → Send a WhatsApp message
4. Follow the sandbox setup instructions
5. Copy your WhatsApp sandbox number

### 5. Start the Application

```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

### 6. Test Locally with ngrok

Open a new terminal:

```bash
# Install ngrok (if not installed)
brew install ngrok  # macOS
# or download from https://ngrok.com/download

# Start ngrok
ngrok http 5000
```

Copy the HTTPS URL (e.g., `https://abc123.ngrok.io`)

### 7. Configure Twilio Webhook

1. Go to Twilio Console
2. Navigate to: Messaging → Settings → WhatsApp Sandbox Settings
3. Set "When a message comes in" to: `https://abc123.ngrok.io/whatsapp`
4. Save

### 8. Test Your Bot!

1. Send a WhatsApp message to your Twilio sandbox number
2. Follow the bot's prompts
3. Check the admin dashboard at `http://localhost:5000/dashboard`
4. Login with your admin credentials

## Testing

Run the automated test suite:

```bash
python test_bot.py
```

## Access Points

- **Home Page**: http://localhost:5000
- **Admin Dashboard**: http://localhost:5000/dashboard
- **Login**: http://localhost:5000/login

Default credentials:
- Username: `admin`
- Password: `changeme123` (change this!)

## What the Bot Collects

The bot will ask for:
1. 👤 Full Name
2. 📧 Email Address
3. 📞 Phone Number
4. 🏢 Company Name (optional)
5. 🎯 Interest/Reason for contact

## Commands

Users can type:
- `restart` or `reset` - Start the form over
- `start` - Begin a new form

## Next Steps

### For Development
- Customize the questions in `app.py`
- Modify the dashboard design in `templates/dashboard.html`
- Add more fields to the database in `models.py`

### For Production
1. Choose a hosting platform (see DEPLOYMENT.md)
2. Set up a production database (PostgreSQL)
3. Change all default passwords
4. Enable HTTPS
5. Configure your custom domain
6. Set up monitoring and backups

## Common Issues

### Port 5000 Already in Use
```bash
# Use a different port
python app.py --port 5001
```

### Database Not Found
```bash
# Initialize database
python
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

### Twilio Not Responding
- Check webhook URL is correct
- Verify it's HTTPS (use ngrok for local testing)
- Check Twilio webhook logs in console

### Can't Login to Dashboard
- Default: admin / changeme123
- Check ADMIN_USERNAME and ADMIN_PASSWORD in .env

## File Structure

```
whatsapp-lead-bot/
├── app.py              # Main application
├── models.py           # Database models
├── config.py           # Configuration
├── requirements.txt    # Dependencies
├── .env                # Your settings (don't commit!)
├── templates/          # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   └── dashboard.html
└── leads.db           # SQLite database (auto-created)
```

## Features

✅ Interactive WhatsApp conversations
✅ Input validation (email, phone)
✅ Session management
✅ Admin dashboard
✅ Lead export (CSV)
✅ Search and filter
✅ Real-time statistics
✅ Responsive design

## Get Help

- 📖 Full documentation: See README.md
- 🚀 Deployment guide: See DEPLOYMENT.md
- 🐛 Issues: Open an issue on GitHub
- 💬 Questions: Check Twilio documentation

## Production Deployment

When ready to deploy:

```bash
# See detailed deployment guides
cat DEPLOYMENT.md
```

Popular options:
- **Heroku**: Easiest, free tier available
- **Railway**: Modern, auto-deploys from Git
- **Render**: Free tier, simple setup
- **DigitalOcean**: Full control, $5/month
- **AWS/GCP**: Enterprise-grade

## Security Checklist

Before going live:

- [ ] Change SECRET_KEY to a random string
- [ ] Change ADMIN_PASSWORD to a strong password
- [ ] Use PostgreSQL instead of SQLite
- [ ] Enable HTTPS
- [ ] Set up database backups
- [ ] Add rate limiting
- [ ] Review Twilio security settings
- [ ] Don't commit .env to Git

## Tips

💡 **Customize Messages**: Edit the message text in `app.py` to match your brand
💡 **Add Fields**: Easy to add more questions - just follow the pattern in the code
💡 **Export Regularly**: Use the CSV export feature to backup your leads
💡 **Monitor Logs**: Keep an eye on errors in the console/logs
💡 **Test First**: Always test changes locally before deploying

---

**Need help?** Check the README.md or open an issue!

Happy lead collecting! 📊
