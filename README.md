# 🏗️ Construction Management System

A simple, user-friendly construction management web application built for site workers, supervisors, and engineers.

## ✨ Features

- 🔐 Simple login with mobile/username
- 🏠 Dashboard with project cards showing profit/loss
- ➕ Easy project creation
- 📦 Material entry with predefined buttons
- 👷 Labor cost tracking
- 💸 Other expenses management
- 📊 Automatic profit/loss calculations
- 📥 PDF report generation
- 📱 Mobile-friendly interface

## 🛠️ Tech Stack

- **Backend:** Python Flask
- **Database:** SQLite + SQLAlchemy
- **Authentication:** Flask-Login
- **Frontend:** HTML + Tailwind CSS
- **Charts:** Chart.js
- **PDF:** WeasyPrint

## 📦 Installation

### Step 1: Install Python
Make sure you have Python 3.8 or higher installed.

### Step 2: Create Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
```

**Activate on Windows:**
```bash
venv\Scripts\activate
```

**Activate on Mac/Linux:**
```bash
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```

The application will start on `http://localhost:5000`

## 🔑 Default Login

**Username:** `admin`  
**Password:** `admin123`

## 📖 How to Use

### 1. Login
- Open browser and go to `http://localhost:5000`
- Enter username/mobile and password
- Click "LOGIN"

### 2. Add a Project
- Click "➕ Add New Project"
- Fill in:
  - Project Name (House Name)
  - Client Name
  - Total Budget (₹)
  - Start Date
  - Status
- Click "✅ Save Project"

### 3. Manage Project
Click "👁️ View Project" on any project card to:

#### Add Materials
1. Click "📦 Add Material" tab
2. Select material type (Cement, Steel, Sand, etc.)
3. Enter quantity and price per unit
4. Click "✅ Add Material"
5. Budget automatically calculated

#### Add Labor
1. Click "👷 Add Labor" tab
2. Select worker type (Mason, Helper, Carpenter, etc.)
3. Enter daily wage and number of days
4. Click "✅ Add Labor"
5. Cost automatically calculated

#### Add Other Expenses
1. Click "💸 Other Expense" tab
2. Select expense type (Transport, Repair, etc.)
3. Enter amount
4. Click "✅ Add Expense"

### 4. Download Report
- Click "📥 Download Report" button
- PDF file will be downloaded with project name
- Share with client or keep for records

### 5. Track Profit/Loss
The system automatically shows:
- 🟢 Green = Profit
- 🔴 Red = Loss
- Progress bar showing budget used
- Remaining money

## 📁 Project Structure

```
LOTUS INTEROR/
│
├── app.py                 # Main application file
├── models.py              # Database models
├── requirements.txt       # Python dependencies
├── README.md             # This file
│
├── routes/               # Route handlers
│   ├── __init__.py
│   ├── auth.py          # Login/Logout
│   ├── main.py          # Dashboard
│   └── project.py       # Project management
│
└── templates/           # HTML templates
    ├── base.html        # Base layout
    ├── auth/
    │   └── login.html   # Login page
    ├── main/
    │   └── dashboard.html   # Dashboard
    └── project/
        ├── add_project.html     # Add project form
        ├── view_project.html    # Project detail page
        └── report_pdf.html      # PDF template
```

## 🎯 Key Features for Site Workers

### ✅ Minimum Typing
- Predefined buttons for materials and labor
- Dropdown menus
- Number-only inputs

### ✅ Automatic Calculations
- Material cost = Quantity × Price
- Labor cost = Daily Wage × Days
- Total spent automatically calculated
- Profit/Loss shown clearly

### ✅ Simple Language
- No technical terms
- Clear error messages
- Big buttons and text
- Icons for visual guidance

### ✅ Mobile-Friendly
- Responsive design
- Large touch targets
- Easy navigation
- Works on all phones

## 💡 Tips

1. **Regular Updates:** Add expenses daily for accurate tracking
2. **Backup:** Database file `construction.db` contains all data
3. **Reports:** Download reports regularly for client meetings
4. **Status:** Mark project as "Completed" when finished

## 🔧 Troubleshooting

### Error: "Port already in use"
```bash
# Change port in app.py, line:
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### Error: "Module not found"
```bash
pip install -r requirements.txt
```

### Database Reset
```bash
# Delete the database file to start fresh
rm construction.db  # On Mac/Linux
del construction.db  # On Windows
```

## 📱 Access from Mobile

1. Find your computer's IP address:
   - Windows: `ipconfig`
   - Mac/Linux: `ifconfig`

2. On mobile browser, go to:
   ```
   http://YOUR_IP_ADDRESS:5000
   ```

   Example: `http://192.168.1.100:5000`

## 🚀 Production Deployment

For production use:

1. Change `SECRET_KEY` in `app.py`
2. Set `debug=False` in `app.py`
3. Use a production server like Gunicorn
4. Set up proper database backup

## 📞 Support

For issues or questions, check:
- Database file exists (`construction.db`)
- All dependencies installed
- Port 5000 is free
- Python version is 3.8+

## 📝 License

Free to use for construction management purposes.

---

**Built with ❤️ for construction workers and site engineers**
