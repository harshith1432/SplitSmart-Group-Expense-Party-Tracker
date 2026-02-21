from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from database import db, init_db
from models import Group, Member, WalletContribution, Expense, ExpenseParticipant
from datetime import datetime

app = Flask(__name__)
CORS(app)
init_db(app)

# Removed deprecated before_first_request


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/group/<int:group_id>')
def group_page(group_id):
    return render_template('group.html', group_id=group_id)

# --- Group APIs ---

@app.route('/api/groups', methods=['POST'])
def create_group():
    data = request.json
    if not data or 'name' not in data:
        return jsonify({"error": "Group name is required"}), 400
    
    new_group = Group(name=data['name'])
    db.session.add(new_group)
    db.session.commit()
    return jsonify({"id": new_group.id, "name": new_group.name}), 201

@app.route('/api/groups', methods=['GET'])
def get_groups():
    groups = Group.query.all()
    return jsonify([{"id": g.id, "name": g.name, "member_count": len(g.members)} for g in groups])

@app.route('/api/groups/<int:group_id>', methods=['GET'])
def get_group_details(group_id):
    group = Group.query.get_or_404(group_id)
    return jsonify({
        "id": group.id,
        "name": group.name,
        "members": [{"id": m.id, "name": m.name} for m in group.members]
    })

@app.route('/api/groups/<int:group_id>/members', methods=['POST'])
def add_member(group_id):
    data = request.json
    if not data or 'name' not in data:
        return jsonify({"error": "Member name is required"}), 400
    
    group = Group.query.get_or_404(group_id)
    new_member = Member(group_id=group_id, name=data['name'])
    db.session.add(new_member)
    db.session.commit()
    return jsonify({"id": new_member.id, "name": new_member.name}), 201

@app.route('/api/members/<int:member_id>', methods=['DELETE'])
def delete_member(member_id):
    member = Member.query.get_or_404(member_id)
    db.session.delete(member)
    db.session.commit()
    return jsonify({"message": "Member deleted successfully"}), 200

@app.route('/api/members/<int:member_id>/activity', methods=['GET'])
def get_member_activity(member_id):
    member = Member.query.get_or_404(member_id)
    activity = []
    
    for participation in member.participations:
        expense = participation.expense
        payer = Member.query.get(expense.created_by_id) if expense.created_by_id else None
        
        # Get companions (other participants in the same expense)
        companions = [p.member.name for p in expense.participants if p.member_id != member.id]
        
        activity.append({
            "title": expense.title,
            "total_amount": expense.total_amount,
            "share_amount": round(participation.share_amount, 2),
            "payer_name": payer.name if payer else "Group Wallet",
            "companions": companions,
            "timestamp": expense.timestamp.isoformat()
        })
    
    # Sort by timestamp descending
    activity.sort(key=lambda x: x['timestamp'], reverse=True)
    
    return jsonify({
        "member_name": member.name,
        "activity": activity
    })

# --- Wallet APIs ---

@app.route('/api/contributions', methods=['POST'])
def add_contribution():
    data = request.json
    if not data or 'member_id' not in data or 'amount' not in data:
        return jsonify({"error": "Member ID and amount are required"}), 400
    
    contribution = WalletContribution(member_id=data['member_id'], amount=float(data['amount']))
    db.session.add(contribution)
    db.session.commit()
    return jsonify({"message": "Contribution added successfully"}), 201

@app.route('/api/groups/<int:group_id>/wallet', methods=['GET'])
def get_wallet_balance(group_id):
    group = Group.query.get_or_404(group_id)
    
    # Total contributed by all members
    total_contributions = 0
    member_contributions = []
    for member in group.members:
        member_total = sum(c.amount for c in member.contributions)
        total_contributions += member_total
        member_contributions.append({
            "member_id": member.id,
            "member_name": member.name,
            "amount": member_total
        })
    
    # Total deducted from wallet for expenses
    wallet_expenses = Expense.query.filter_by(group_id=group_id, created_by_id=None).all()
    total_deducted = sum(e.total_amount for e in wallet_expenses)
    
    return jsonify({
        "total_wallet": round(total_contributions - total_deducted, 2),
        "total_contributions": total_contributions,
        "total_deducted": total_deducted,
        "contributions": member_contributions
    })

# --- Expense APIs ---

@app.route('/api/groups/<int:group_id>/expenses', methods=['POST'])
def add_expense(group_id):
    data = request.json
    # Expected data: {title, amount, payer_id: member_id or null, participants: [member_ids]}
    if not data or 'title' not in data or 'amount' not in data or 'participants' not in data:
        return jsonify({"error": "Missing required fields"}), 400
    
    amount = float(data['amount'])
    participants_ids = data['participants']
    if not participants_ids:
        return jsonify({"error": "At least one participant is required"}), 400
    
    payer_id = data.get('payer_id')
    if payer_id == "wallet" or payer_id == 0 or payer_id == "0":
        payer_id = None
    
    timestamp = datetime.utcnow()
    if 'timestamp' in data and data['timestamp']:
        try:
            timestamp = datetime.fromisoformat(data['timestamp'])
        except ValueError:
            pass
            
    share_amount = amount / len(participants_ids)
    
    expense = Expense(
        group_id=group_id,
        title=data['title'],
        total_amount=amount,
        created_by_id=payer_id,
        timestamp=timestamp
    )
    db.session.add(expense)
    db.session.flush() # Get expense.id
    
    for m_id in participants_ids:
        participation = ExpenseParticipant(
            expense_id=expense.id,
            member_id=m_id,
            share_amount=share_amount
        )
        db.session.add(participation)
        
    db.session.commit()
    return jsonify({"message": "Expense added successfully"}), 201

@app.route('/api/groups/<int:group_id>/expenses', methods=['GET'])
def get_expenses(group_id):
    expenses = Expense.query.filter_by(group_id=group_id).order_by(Expense.timestamp.desc()).all()
    result = []
    for e in expenses:
        payer = Member.query.get(e.created_by_id) if e.created_by_id else None
        result.append({
            "id": e.id,
            "title": e.title,
            "amount": e.total_amount,
            "payer_name": payer.name if payer else "Group Wallet",
            "timestamp": e.timestamp.isoformat(),
            "participants": [{"id": p.member_id, "name": p.member.name} for p in e.participants]
        })
    return jsonify(result)

@app.route('/api/groups/<int:group_id>/balances', methods=['GET'])
def get_balances(group_id):
    group = Group.query.get_or_404(group_id)
    balances = []
    
    for member in group.members:
        # Total contributed to wallet
        total_contributed = sum(c.amount for c in member.contributions)
        
        # Total expenses participated in
        total_spent = sum(p.share_amount for p in member.participations)
        
        # Net balance: Positive means they should receive money, Negative means they owe
        net_balance = total_contributed - total_spent
        
        balances.append({
            "member_id": member.id,
            "member_name": member.name,
            "total_contributed": total_contributed,
            "total_spent": total_spent,
            "net_balance": round(net_balance, 2)
        })
        
    return jsonify(balances)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
