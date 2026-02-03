from flask import Flask, request, render_template, jsonify, redirect, url_for, session as flask_session
from twilio.twiml.messaging_response import MessagingResponse
from datetime import datetime, timedelta
import os
import re
from functools import wraps
from models import db, Lead, Session
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

# In-memory session store (consider Redis for production)
active_sessions = {}
SESSION_TIMEOUT = timedelta(minutes=30)


def cleanup_expired_sessions():
    """Remove expired sessions"""
    current_time = datetime.utcnow()
    expired = [user for user, data in active_sessions.items() 
               if current_time - data.get('last_activity', current_time) > SESSION_TIMEOUT]
    for user in expired:
        active_sessions.pop(user, None)


def validate_phone(phone):
    """Validate phone number format"""
    cleaned = ''.join(filter(str.isdigit, phone))
    return len(cleaned) >= 10


def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def require_auth(f):
    """Decorator for protected routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not flask_session.get('authenticated'):
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    """Handle incoming WhatsApp messages"""
    cleanup_expired_sessions()
    
    user = request.form.get("From")
    msg = request.form.get("Body", "").strip()
    
    resp = MessagingResponse()
    
    # Handle empty messages
    if not msg:
        resp.message("Please send a valid message.")
        return str(resp)
    
    # Handle restart command
    if msg.lower() in ['restart', 'reset', 'start']:
        active_sessions.pop(user, None)
        resp.message("🔄 Session reset. Let's start fresh!\n\n👋 Welcome to our service!\nPlease enter your full name:")
        active_sessions[user] = {"step": "name", "last_activity": datetime.utcnow()}
        return str(resp)
    
    # Initialize new session
    if user not in active_sessions:
        active_sessions[user] = {"step": "name", "last_activity": datetime.utcnow()}
        resp.message("👋 Welcome to our service!\nPlease enter your full name:")
        return str(resp)
    
    # Update last activity
    active_sessions[user]["last_activity"] = datetime.utcnow()
    step = active_sessions[user]["step"]
    
    # Step 1: Name
    if step == "name":
        if len(msg) < 2:
            resp.message("❌ Name too short. Please enter your full name:")
        else:
            active_sessions[user]["name"] = msg
            active_sessions[user]["step"] = "email"
            resp.message(f"Thanks {msg}! 😊\n📧 Now enter your email address:")
    
    # Step 2: Email
    elif step == "email":
        if not validate_email(msg):
            resp.message("❌ Invalid email format. Please enter a valid email address:")
        else:
            active_sessions[user]["email"] = msg
            active_sessions[user]["step"] = "phone"
            resp.message("📞 Great! Now enter your contact number:")
    
    # Step 3: Phone
    elif step == "phone":
        if not validate_phone(msg):
            resp.message("❌ Invalid phone number. Please enter at least 10 digits:")
        else:
            active_sessions[user]["phone"] = msg
            active_sessions[user]["step"] = "company"
            resp.message("🏢 Almost done! What company do you work for?\n(Type 'skip' if not applicable)")
    
    # Step 4: Company
    elif step == "company":
        if msg.lower() != 'skip':
            active_sessions[user]["company"] = msg
        else:
            active_sessions[user]["company"] = "N/A"
        
        active_sessions[user]["step"] = "interest"
        resp.message("🎯 Finally, what are you interested in?\n(e.g., Product Demo, Partnership, Support)")
    
    # Step 5: Interest/Reason
    elif step == "interest":
        active_sessions[user]["interest"] = msg
        
        # Save to database
        try:
            lead = Lead(
                whatsapp_number=user,
                name=active_sessions[user]["name"],
                email=active_sessions[user]["email"],
                phone=active_sessions[user]["phone"],
                company=active_sessions[user]["company"],
                interest=active_sessions[user]["interest"],
                timestamp=datetime.utcnow()
            )
            db.session.add(lead)
            db.session.commit()
            
            # Send confirmation
            confirmation = f"""✅ Thank you, {active_sessions[user]['name']}!

Your information has been saved:
━━━━━━━━━━━━━━━━
👤 Name: {active_sessions[user]['name']}
📧 Email: {active_sessions[user]['email']}
📞 Phone: {active_sessions[user]['phone']}
🏢 Company: {active_sessions[user]['company']}
🎯 Interest: {active_sessions[user]['interest']}
━━━━━━━━━━━━━━━━

We'll get back to you soon! 🚀

Type 'restart' to submit another form."""
            
            resp.message(confirmation)
            
            # Clear session
            active_sessions.pop(user, None)
            
        except Exception as e:
            print(f"Error saving lead: {e}")
            resp.message("❌ Error saving data. Please try again later or contact support.")
    
    return str(resp)


@app.route("/")
def index():
    """Home page"""
    return render_template('index.html')


@app.route("/login", methods=["GET", "POST"])
def login():
    """Admin login"""
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        if username == app.config['ADMIN_USERNAME'] and password == app.config['ADMIN_PASSWORD']:
            flask_session['authenticated'] = True
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error="Invalid credentials")
    
    return render_template('login.html')


@app.route("/logout")
def logout():
    """Admin logout"""
    flask_session.pop('authenticated', None)
    return redirect(url_for('index'))


@app.route("/dashboard")
@require_auth
def dashboard():
    """Admin dashboard"""
    leads = Lead.query.order_by(Lead.timestamp.desc()).all()
    return render_template('dashboard.html', leads=leads)


@app.route("/api/leads")
@require_auth
def get_leads():
    """API endpoint to get leads as JSON"""
    leads = Lead.query.order_by(Lead.timestamp.desc()).all()
    return jsonify([lead.to_dict() for lead in leads])


@app.route("/api/leads/<int:lead_id>", methods=["DELETE"])
@require_auth
def delete_lead(lead_id):
    """Delete a lead"""
    lead = Lead.query.get_or_404(lead_id)
    db.session.delete(lead)
    db.session.commit()
    return jsonify({"success": True})


@app.route("/api/stats")
@require_auth
def get_stats():
    """Get statistics"""
    total_leads = Lead.query.count()
    today = datetime.utcnow().date()
    today_leads = Lead.query.filter(
        db.func.date(Lead.timestamp) == today
    ).count()
    
    # Get leads by interest
    interests = db.session.query(
        Lead.interest, 
        db.func.count(Lead.id)
    ).group_by(Lead.interest).all()
    
    return jsonify({
        "total_leads": total_leads,
        "today_leads": today_leads,
        "interests": [{"name": i[0], "count": i[1]} for i in interests]
    })


@app.route("/export")
@require_auth
def export_leads():
    """Export leads as CSV"""
    import csv
    from io import StringIO
    from flask import make_response
    
    leads = Lead.query.order_by(Lead.timestamp.desc()).all()
    
    si = StringIO()
    writer = csv.writer(si)
    writer.writerow(['ID', 'Name', 'Email', 'Phone', 'Company', 'Interest', 'WhatsApp', 'Timestamp'])
    
    for lead in leads:
        writer.writerow([
            lead.id,
            lead.name,
            lead.email,
            lead.phone,
            lead.company,
            lead.interest,
            lead.whatsapp_number,
            lead.timestamp.strftime('%Y-%m-%d %H:%M:%S')
        ])
    
    output = make_response(si.getvalue())
    output.headers["Content-Disposition"] = f"attachment; filename=leads_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    output.headers["Content-type"] = "text/csv"
    return output


@app.before_request
def before_request():
    """Create tables before first request"""
    db.create_all()


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)
