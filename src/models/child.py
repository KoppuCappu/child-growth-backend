from flask_sqlalchemy import SQLAlchemy
from src.models.user import db
from datetime import datetime

class Child(db.Model):
    __tablename__ = 'children'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(255), nullable=False, index=True)  # Google user ID
    name = db.Column(db.String(100), nullable=False)
    gender = db.Column(db.String(10), nullable=False)  # 'boy' or 'girl'
    birth_date = db.Column(db.Date, nullable=False)
    birth_height = db.Column(db.Float, nullable=True)  # 出生時身長 (cm)
    birth_weight = db.Column(db.Float, nullable=True)  # 出生時体重 (kg)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.name,
            'gender': self.gender,
            'birth_date': self.birth_date.isoformat() if self.birth_date else None,
            'birth_height': self.birth_height,
            'birth_weight': self.birth_weight,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @classmethod
    def create_from_dict(cls, data, user_id):
        child = cls(
            user_id=user_id,
            name=data.get('name'),
            gender=data.get('gender'),
            birth_date=datetime.fromisoformat(data.get('birth_date')).date() if data.get('birth_date') else None,
            birth_height=data.get('birth_height'),
            birth_weight=data.get('birth_weight')
        )
        return child
