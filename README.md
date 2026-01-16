# FinWise - Smart Expense & Income Tracker 💰

A modern, fully responsive web-based expense and income tracker built with Flask. Features an intuitive app-like interface with smart categorization, time-based filtering, and seamless mobile/PC optimization.

## 🚀 Features

### 💳 Core Functionality
- **Dual Tracking**: Record both expenses and income with categories and dates
- **Smart Categorization**: Automatic emoji icons for expense categories (Food 🍽️, Transport 🚗, etc.)
- **Data Persistence**: Secure CSV storage with automatic data migration
- **Edit Functionality**: Modify existing entries with confirmation dialogs

### 📊 Advanced Analytics
- **Time-Based Views**: Switch between Category, Day, Month, and Year classifications
- **Monthly Totals**: Automatic calculation of income, expenses, and net balance
- **Visual Dashboard**: Card-based summary with intuitive icons and colors
- **Transaction History**: Organized display with date sorting

### 📱 Responsive Design
- **Mobile-First**: Optimized for smartphones with touch-friendly interfaces
- **Tablet Support**: Adaptive layouts for various tablet orientations
- **Desktop Enhancement**: Large screen optimizations with improved spacing
- **Cross-Device**: Seamless experience across all devices and screen sizes

### 🎨 Modern UI/UX
- **App-Like Interface**: Native app feel with cards, gradients, and animations
- **Dark Mode Ready**: Clean design that works with system themes
- **Accessibility**: Proper contrast, touch targets, and keyboard navigation
- **Performance**: Fast loading with optimized CSS and minimal dependencies

## 🛠️ Technologies Used

- **Backend**: Python 3.8+, Flask framework
- **Frontend**: HTML5, CSS3 with responsive design, Font Awesome icons
- **Data Storage**: CSV files with automatic migration
- **Environment**: Virtual environment management
- **Typography**: Google Fonts (Poppins) for modern typography

## 📋 Prerequisites

- Python 3.8 or higher
- pip package manager
- Modern web browser (Chrome, Firefox, Safari, Edge)

## 🚀 Installation & Setup

1. **Clone or Download**:
   ```bash
   # Place project files in your desired directory
   cd /path/to/your/projects
   ```

2. **Create Virtual Environment**:
   ```bash
   python3 -m venv .venv-1
   source .venv-1/bin/activate  # Linux/Mac
   # OR
   .venv-1\Scripts\activate     # Windows
   ```

3. **Install Dependencies**:
   ```bash
   pip install flask
   ```

4. **Launch Application**:
   ```bash
   python app.py
   ```

5. **Access the App**:
   - Open browser: `http://localhost:5000`
   - Start tracking your finances!

## 📁 Project Structure

```
FinWise/
├── app.py                 # Flask application with routing and logic
├── utils.py               # Data processing and CSV management
├── templates/
│   └── index.html         # Main responsive HTML template
├── static/
│   └── style.css          # Comprehensive responsive styles
├── data/
│   └── data.csv          # Financial data storage
└── README.md             # This documentation
```

## 🎯 How to Use

### Adding Transactions
1. Select transaction type (Expense 💸 or Income 💰)
2. Enter amount and category
3. Choose date
4. Click "Add Entry"

### Viewing Data
- **Default View**: Transactions grouped by category
- **Time Filters**: Click period buttons to view by Day/Month/Year
- **Summary Cards**: Quick overview of monthly totals

### Managing Transactions
- **Edit**: Click "Edit" button on any transaction
- **Clear Data**: Use "Clear All Data" with confirmation

## 📱 Device Optimization

### 📱 Smartphones (320px - 480px)
- Single-column card layouts
- Touch-optimized buttons (44px minimum)
- Vertical form stacking
- Full-width interactive elements
- Prevents iOS zoom with 16px font size

### 📱 Tablets (481px - 1023px)
- Adaptive grid layouts (1-2 columns)
- Optimized spacing and typography
- Touch-friendly navigation
- Responsive modal dialogs

### 💻 Desktop (1024px+)
- Multi-column dashboard
- Enhanced hover effects
- Larger touch targets
- Improved visual hierarchy
- Print-friendly styles included

## 🔧 Customization

### Styling
```css
/* Edit static/style.css */
:root {
  --primary-color: #3498db;
  --success-color: #27ae60;
  --danger-color: #e74c3c;
}
```

### Categories & Icons
```python
# Modify app.py get_category_icon() function
icons = {
    'your-category': '🎯',
    # Add more mappings
}
```

### Layout
- Edit `templates/index.html` for structural changes
- Modify `app.py` for backend logic
- Update `utils.py` for data processing

## 📊 Data Format

```
id,amount,category,date,type
abc123,500.00,Salary,2026-01-15,income
def456,25.50,Groceries,2026-01-14,expense
```

## 🐛 Troubleshooting

### Common Issues
- **App won't start**: Check Python version and Flask installation
- **Data not saving**: Verify write permissions on data/ directory
- **Styling issues**: Clear browser cache and check CSS loading
- **Mobile display**: Test with browser dev tools device simulation

### Debug Mode
```bash
# Run with debug logging
FLASK_DEBUG=1 python app.py
```

## 🔒 Security Notes

- Data stored locally in CSV format
- No external API dependencies
- Client-side validation only
- Suitable for personal use

## 📈 Future Enhancements

- [ ] Export to PDF/Excel
- [ ] Budget planning features
- [ ] Recurring transaction support
- [ ] Data visualization charts
- [ ] Multi-user support
- [ ] Cloud backup integration

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit pull request

## 📄 License

Open source - modify and distribute freely.

---

**Built with ❤️ using Flask | Optimized for all devices**