import csv
from datetime import datetime
import uuid

def add_expense(amount, category, date, entry_type):
    entry_id = str(uuid.uuid4())[:8]  # Short unique ID
    with open("data/data.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([entry_id, amount, category, date, entry_type])


def view_expenses(time_period='category'):
    try:
        with open("data/data.csv", "r") as file:
            reader = csv.reader(file)
            entries = list(reader)
        
        # Migrate old entries to add ID
        migrated = False
        for i, row in enumerate(entries):
            if len(row) == 4:  # Old format: amount,category,date,type
                row.insert(0, str(uuid.uuid4())[:8])  # Add ID at beginning
                migrated = True
        
        if migrated:
            # Save migrated data
            with open("data/data.csv", "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(entries)
        
        # Now process
        valid_entries = []
        for row in entries:
            if len(row) >= 5:  # id, amount, category, date, type
                try:
                    datetime.strptime(row[3], "%Y-%m-%d")
                    valid_entries.append(row)
                except ValueError:
                    continue
        
        # Group by type and time period
        from collections import defaultdict
        grouped = {'expense': defaultdict(list), 'income': defaultdict(list)}
        
        for entry in valid_entries:
            entry_type = entry[4]
            category = entry[2]
            date_str = entry[3]
            date_obj = datetime.strptime(date_str, "%Y-%m-%d")
            
            if time_period == 'category':
                # Original grouping by category
                grouped[entry_type][category].append(entry)
            elif time_period == 'month':
                # Group by YYYY-MM
                period_key = f"{date_obj.year}-{date_obj.month:02d}"
                group_key = f"{category} ({period_key})"
                grouped[entry_type][group_key].append(entry)
            elif time_period == 'day':
                # Group by YYYY-MM-DD
                period_key = date_str
                group_key = f"{category} ({period_key})"
                grouped[entry_type][group_key].append(entry)
            elif time_period == 'year':
                # Group by YYYY
                period_key = str(date_obj.year)
                group_key = f"{category} ({period_key})"
                grouped[entry_type][group_key].append(entry)
        
        # Sort within each group by date ascending (oldest first)
        for typ in grouped:
            for cat in grouped[typ]:
                grouped[typ][cat].sort(key=lambda x: datetime.strptime(x[3], "%Y-%m-%d"))
        
        # Calculate monthly totals
        now = datetime.now()
        current_month = now.strftime("%Y-%m")
        total_income = 0.0
        total_expenses = 0.0
        for entry in valid_entries:
            entry_date = entry[3][:7]  # YYYY-MM
            if entry_date == current_month:
                amount = float(entry[1])
                if entry[4] == 'income':
                    total_income += amount
                else:
                    total_expenses += amount
        
        return {
            'grouped': grouped,
            'total_income': total_income,
            'total_expenses': total_expenses,
            'net_balance': total_income - total_expenses
        }
    except FileNotFoundError:
        return {
            'grouped': {'expense': {}, 'income': {}},
            'total_income': 0.0,
            'total_expenses': 0.0,
            'net_balance': 0.0
        }


def clear_expenses():
    open("data/data.csv", "w").close()

def update_expense(entry_id, amount, category, date, entry_type):
    # Read all entries
    entries = []
    try:
        with open("data/data.csv", "r") as file:
            reader = csv.reader(file)
            entries = list(reader)
    except FileNotFoundError:
        return False
    
    # Find and update
    for i, entry in enumerate(entries):
        if len(entry) > 0 and entry[0] == entry_id:
            entries[i] = [entry_id, amount, category, date, entry_type]
            break
    else:
        return False  # Not found
    
    # Write back
    with open("data/data.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(entries)
    return True
