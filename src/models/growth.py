from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from src.models.user import db

class GrowthRecord(db.Model):
    """成長記録モデル"""
    __tablename__ = 'growth_records'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(255), nullable=False, index=True)  # Google User ID
    date = db.Column(db.Date, nullable=False)
    height = db.Column(db.Float, nullable=True)  # 身長 (cm)
    weight = db.Column(db.Float, nullable=True)  # 体重 (kg)
    notes = db.Column(db.Text, nullable=True)    # メモ
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<GrowthRecord {self.user_id} - {self.date}>'

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'date': self.date.isoformat() if self.date else None,
            'height': self.height,
            'weight': self.weight,
            'notes': self.notes,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

class Vaccination(db.Model):
    """予防接種記録モデル"""
    __tablename__ = 'vaccinations'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(255), nullable=False, index=True)  # Google User ID
    date = db.Column(db.Date, nullable=False)
    vaccine = db.Column(db.String(255), nullable=False)  # ワクチン名
    notes = db.Column(db.Text, nullable=True)            # メモ
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<Vaccination {self.user_id} - {self.vaccine}>'

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'date': self.date.isoformat() if self.date else None,
            'vaccine': self.vaccine,
            'notes': self.notes,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

class DiaryEntry(db.Model):
    """成長日記モデル"""
    __tablename__ = 'diary_entries'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(255), nullable=False, index=True)  # Google User ID
    date = db.Column(db.Date, nullable=False)
    title = db.Column(db.String(255), nullable=False)    # タイトル
    content = db.Column(db.Text, nullable=False)         # 内容
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<DiaryEntry {self.user_id} - {self.title}>'

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'date': self.date.isoformat() if self.date else None,
            'title': self.title,
            'content': self.content,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
