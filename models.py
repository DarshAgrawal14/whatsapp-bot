from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Lead(db.Model):
    """Lead model for storing contact information"""
    __tablename__ = 'leads'
    
    id = db.Column(db.Integer, primary_key=True)
    whatsapp_number = db.Column(db.String(50), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    company = db.Column(db.String(100))
    interest = db.Column(db.String(200))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'whatsapp_number': self.whatsapp_number,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'company': self.company,
            'interest': self.interest,
            'timestamp': self.timestamp.isoformat()
        }
    
    def __repr__(self):
        return f'<Lead {self.name} - {self.email}>'


class Session(db.Model):
    """Session model for tracking user conversations"""
    __tablename__ = 'sessions'
    
    id = db.Column(db.Integer, primary_key=True)
    whatsapp_number = db.Column(db.String(50), nullable=False, unique=True)
    current_step = db.Column(db.String(20))
    data = db.Column(db.Text)  # JSON string of collected data
    last_activity = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Session {self.whatsapp_number} - {self.current_step}>'
