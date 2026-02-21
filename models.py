from datetime import datetime
from database import db

class Group(db.Model):
    __tablename__ = 'groups'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    members = db.relationship('Member', backref='group', lazy=True, cascade="all, delete-orphan")
    expenses = db.relationship('Expense', backref='group', lazy=True, cascade="all, delete-orphan")

class Member(db.Model):
    __tablename__ = 'members'
    id = db.Column(db.Integer, primary_key=True)
    group_id = db.Column(db.Integer, db.ForeignKey('groups.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    
    contributions = db.relationship('WalletContribution', backref='member', lazy=True, cascade="all, delete-orphan")
    participations = db.relationship('ExpenseParticipant', backref='member', lazy=True, cascade="all, delete-orphan")

class WalletContribution(db.Model):
    __tablename__ = 'wallet_contributions'
    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('members.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class Expense(db.Model):
    __tablename__ = 'expenses'
    id = db.Column(db.Integer, primary_key=True)
    group_id = db.Column(db.Integer, db.ForeignKey('groups.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    total_amount = db.Column(db.Float, nullable=False)
    created_by_id = db.Column(db.Integer, db.ForeignKey('members.id'), nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    participants = db.relationship('ExpenseParticipant', backref='expense', lazy=True, cascade="all, delete-orphan")

class ExpenseParticipant(db.Model):
    __tablename__ = 'expense_participants'
    id = db.Column(db.Integer, primary_key=True)
    expense_id = db.Column(db.Integer, db.ForeignKey('expenses.id'), nullable=False)
    member_id = db.Column(db.Integer, db.ForeignKey('members.id'), nullable=False)
    share_amount = db.Column(db.Float, nullable=False)
