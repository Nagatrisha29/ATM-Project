from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Initial Data (In a real app, this would be in a database)
user_data = {
    "pin": "1234",
    "balance": 1000,
    "transactions": ["Initial deposit: $1000"]
}

@app.route('/')
def index():
    return render_template('index.html', balance=user_data["balance"])

@app.route('/change_pin', methods=['GET', 'POST'])
def change_pin():
    if request.method == 'POST':
        old_p = request.form.get('old_pin')
        new_p = request.form.get('new_pin')
        confirm_p = request.form.get('confirm_pin')

        if old_p == user_data["pin"]:
            if new_p == confirm_p:
                user_data["pin"] = new_p
                return render_template('index.html', message="PIN changed successfully!", balance=user_data["balance"])
            else:
                return render_template('pin_change.html', error="PIN mismatch!")
        else:
            return render_template('pin_change.html', error="Incorrect old PIN")
    
    return render_template('pin_change.html')

if __name__ == '__main__':
    app.run(debug=True)