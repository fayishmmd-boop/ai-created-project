from flask import Flask, render_template, request, redirect
from utils import add_expense, view_expenses, clear_expenses, update_expense
                                                            
app = Flask(__name__)

def get_category_icon(category):
    """Return an appropriate icon for a category"""
    icons = {
        'food': '🍽️',
        'restaurant': '🍽️',
        'groceries': '🛒',
        'dining': '🍽️',
        'transport': '🚗',
        'travel': '✈️',
        'bus': '🚌',
        'taxi': '🚕',
        'fuel': '⛽',
        'entertainment': '🎬',
        'movie': '🎥',
        'game': '🎮',
        'shopping': '🛍️',
        'clothes': '👕',
        'electronics': '📱',
        'health': '🏥',
        'medical': '💊',
        'fitness': '💪',
        'education': '📚',
        'books': '📖',
        'utilities': '💡',
        'electricity': '⚡',
        'water': '💧',
        'internet': '🌐',
        'phone': '📞',
        'rent': '🏠',
        'house': '🏠',
        'salary': '💼',
        'business': '💼',
        'freelance': '💻',
        'investment': '📈',
        'gift': '🎁',
        'other': '📦'
    }
    
    category_lower = category.lower()
    for key, icon in icons.items():
        if key in category_lower:
            return icon
    
    return '📦'  # Default icon

@app.template_filter('get_category_icon')
def get_category_icon_filter(category):
    return get_category_icon(category)

@app.template_filter('sum_amounts')
def sum_amounts_filter(entries):
    return sum(float(entry[1]) for entry in entries)

@app.route("/")
def index():
    time_period = request.args.get('period', 'category')
    data = view_expenses(time_period)
    return render_template("index.html", 
                           expenses=data['grouped']['expense'], 
                           income=data['grouped']['income'],
                           total_income=data['total_income'],
                           total_expenses=data['total_expenses'],
                           net_balance=data['net_balance'],
                           current_period=time_period)

@app.route("/add", methods=["POST"])
def add():
    amount = request.form["amount"]
    category = request.form["category"]
    date = request.form["date"]
    entry_type = request.form["type"]
    entry_id = request.form.get("entry_id")
    if entry_id:  # Edit mode
        update_expense(entry_id, amount, category, date, entry_type)
    else:  # Add mode
        add_expense(amount, category, date, entry_type)
    return redirect("/")

@app.route("/clear", methods=["POST"])
def clear():
    clear_expenses()
    return redirect("/")

if __name__ == "__main__":
    app.run(host='0.0.0.0', debug=True)
