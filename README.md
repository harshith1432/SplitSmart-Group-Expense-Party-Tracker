# SplitSmart — Group Expense & Shared Wallet Tracker

[![CI](https://github.com/harshith1432/SplitSmart-Group-Expense-Party-Tracker/actions/workflows/ci.yml/badge.svg)](https://github.com/harshith1432/SplitSmart-Group-Expense-Party-Tracker/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) ![Python](https://img.shields.io/badge/python-3.12-blue.svg)

SplitSmart is a full-stack web application designed to help friends manage party, trip, and outing expenses fairly. It features a modern, premium UI with a group wallet system, smart expense splitting, and detailed member activity tracking.

## 🎯 Objective

- Fairly manage group expenses.
- Track wallet contributions per member.
- Split costs only among selected participants.
- Provide real-time balances (who owes whom).
- Maintain detailed history of spending and companions.

## ✨ Features

- **User & Group Management**: Create groups and add members easily.
- **Group Wallet**: Pooled money management with individual contribution tracking.
- **Improved Splitting**: Split expenses between specific members with a real-time "cost per person" preview.
- **Wallet Deduction**: Pay for expenses directly from the group wallet.
- **Member Activity History**: Click any member to see exactly what they spent, when, and with whom.
- **Premium UI**: State-of-the-art dark theme with Purple, Black, and Blue aesthetics, glassmorphism, and smooth animations.
- **Custom Timestamps**: Log expenses with custom dates and times.

## 🛠️ Tech Stack

- **Backend**: Python (Flask)
- **Database**: PostgreSQL (Neon.tech)
- **ORM**: SQLAlchemy
- **Frontend**: HTML5, CSS3 (Vanilla), JavaScript (ES6+)
- **Environment**: `.env` for secure configuration.

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- A PostgreSQL database (Neon.tech connection string provided in your `.env`)

### Installation

1. **Clone the repository**:
   ```bash
   cd "SplitSmart – Group Expense & Party Tracker"
   ```

2. **Install dependencies**:
   ```bash
   pip install flask flask-sqlalchemy psycopg2-binary flask-cors python-dotenv
   ```

3. **Configure Environment Variables**:
   Create a `.env` file in the root directory (one has been created for you) and add your database URL:
   ```env
   DATABASE_URL=your_postgresql_connection_string
   ```

4. **Run the Application**:
   ```bash
   python app.py
   ```
   The application will be available at `http://127.0.0.1:5000`.

## 📖 How to Use

1. **Create a Group**: From the Home page, click "+ New Group" and give it a name like "Goa Trip".
2. **Add Members**: Enter the group dashboard and use the "+ Member" button to add your friends.
3. **Add Funds**: If everyone is pooling money, use "Add Funds" to track how much each person contributes to the wallet.
4. **Log an Expense**:
   - Click "Add Expense".
   - Choose a title (e.g., "Dinner").
   - Enter the amount.
   - **Select Payer**: Pick "Group Wallet" or a specific person who paid out-of-pocket.
   - **Select Participants**: Check the boxes for only those who should pay for this specific expense.
   - **Set Date**: Adjust the date/time if it's a past expense.
5. **View Balances**: The dashboard automatically calculates if someone should receive money (Green) or owes money (Red).
6. **Check Activity**: Click on any member's name to see their personal spending history and who they went out with!

## 🔐 Security

- **.env**: Your database credentials are stored in `.env`.
- **.gitignore**: The `.env` file is excluded from git to prevent accidental exposure.

---
Built with ❤️ for fair spending.
