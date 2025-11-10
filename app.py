from flask import Flask, request, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy 

# Initialize the Flask application
app = Flask(__name__)

# --- DATABASE CONFIGURATION ---
# Configures Flask to use an SQLite database named 'site.db'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False 
db = SQLAlchemy(app)

# --- Database Models (Tables) ---

# This class defines the structure of the 'order' table
class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    address = db.Column(db.Text, nullable=False)
    items_json = db.Column(db.Text, nullable=False)
    notes = db.Column(db.Text, nullable=True)
    
    def __repr__(self):
        return f"Order('{self.id}', '{self.full_name}')"

# This class defines the structure of the 'reservation' table
class Reservation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    date = db.Column(db.String(20), nullable=False)
    time = db.Column(db.String(20), nullable=False)
    guests = db.Column(db.Integer, nullable=False)
    
    def __repr__(self):
        return f"Reservation('{self.id}', '{self.full_name}')"

# Function to create the database tables if they don't exist
with app.app_context():
    db.create_all()

# ====================================================================
# === 1. ROUTES FOR PAGE DISPLAY (GET Requests) ===
# ====================================================================

@app.route('/')
def index():
    # Serves the main homepage
    return render_template('index.html')

# === NEW: ADMIN DASHBOARD ROUTE (Retrieves ALL Data) ===
@app.route('/admin-dashboard')
def admin_dashboard():
    # Fetch all records from the Order table
    all_orders = Order.query.all()
    # Fetch all records from the Reservation table
    all_reservations = Reservation.query.all()
    
    # Pass the data lists to the admin_dashboard.html template
    return render_template(
        'admin_dashboard.html', 
        orders=all_orders, 
        reservations=all_reservations
    )

@app.route('/hot-coffee')
def hot_coffee():
    return render_template('hot-coffee.html')

@app.route('/brew-coffee')
def brew_coffee():
    return render_template('brew-coffee.html')

@app.route('/cold-coffee')
def cold_coffee():
    return render_template('cold-coffee.html')

@app.route('/iced-coffee')
def iced_coffee():
    return render_template('iced-coffee.html')

@app.route('/pastries')
def pastries():
    return render_template('pastries.html')


@app.route('/confirmation/<int:order_id>')
def confirmation(order_id):
    # Retrieve the specific order from the database using the ID provided in the URL
    order = Order.query.get_or_404(order_id)
    
    # Pass the retrieved order object to the HTML template
    return render_template('confirmation.html', order=order)

# ====================================================================
# === 2. ROUTES FOR FORM PROCESSING (POST Requests) ===
# ====================================================================

@app.route('/place-order', methods=['POST'])
def place_order():
    order_data = request.form.to_dict()
    
    # 1. Get all selected items (dynamic dropdowns)
    items_list = request.form.getlist('items[]')
    
    # 2. Convert the complex item list to a comma-separated string for easy saving
    items_saved = ", ".join(items_list)
    
    # 3. Create a new Order object with the collected data
    new_order = Order(
        full_name=order_data.get('name'),
        phone=order_data.get('phone'),
        address=order_data.get('address'),
        items_json=items_saved,
        notes=order_data.get('notes')
    )
    
    # 4. Add the new order to the database session and commit it
    db.session.add(new_order)
    db.session.commit()
    
    # 5. Redirect to the confirmation page, passing the order ID in the URL
    return redirect(url_for('confirmation', order_id=new_order.id))


@app.route('/book-table', methods=['POST'])
def book_table():
    reservation_data = request.form.to_dict()

    # 1. Create a new Reservation object
    new_reservation = Reservation(
        full_name=reservation_data.get('book-name'),
        phone=reservation_data.get('book-phone'),
        date=reservation_data.get('book-date'),
        time=reservation_data.get('book-time'),
        guests=reservation_data.get('book-guests')
    )

    # 2. Add the new reservation to the database and commit
    db.session.add(new_reservation)
    db.session.commit()
    
    # 3. For reservations, we use the reservation ID but pass it to the order confirmation page
    # The confirmation page logic (using the 'order_id' which is actually the reservation ID)
    # handles whether it's an order or reservation based on the data it retrieves.
    return redirect(url_for('confirmation', order_id=new_reservation.id))


# ====================================================================
# === 3. SERVER STARTUP ===
# ====================================================================

# This is standard code to start the server.
if __name__ == '__main__':
    app.run(debug=True)
