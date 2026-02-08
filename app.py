from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary storage (in-memory, resets on server restart)
contacts = []

class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

@app.route('/')
def index():
    """Display the main page with contact list"""
    return render_template('index.html', contacts=contacts)

@app.route('/add', methods=['POST'])
def add_contact():
    """Add a new contact to the list"""
    name = request.form.get('name')
    phone = request.form.get('phone')
    email = request.form.get('email')
    
    if name and phone and email:
        new_contact = Contact(name, phone, email)
        contacts.append(new_contact)
    
    return redirect(url_for('index'))

@app.route('/clear', methods=['POST'])
def clear_contacts():
    """Clear all contacts"""
    contacts.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)