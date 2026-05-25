from flask import Flask, render_template, request, redirect, session
from flask_mysqldb import MySQL

# Create Flask App
app = Flask(__name__)

app.secret_key = 'secretkey'

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'mahi'
app.config['MYSQL_DB'] = 'lostfound'

# Initialize MySQL
mysql = MySQL(app)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        # Validation

        if len(name) < 3:
            return "Name must contain at least 3 characters"

        if len(password) < 6:
            return "Password must contain at least 6 characters"

        cur = mysql.connection.cursor()

        # Check existing email

        cur.execute("SELECT * FROM users WHERE email=%s", (email,))

        existing_user = cur.fetchone()

        if existing_user:
            return "Email already registered"

        cur.execute(
            "INSERT INTO users(name,email,password,role) VALUES(%s,%s,%s,%s)",
            (name, email, password, 'student')
        )

        mysql.connection.commit()

        cur.close()

        return redirect('/login')

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        cur = mysql.connection.cursor()

        cur.execute(
            "SELECT * FROM users WHERE email=%s AND password=%s",
            (email, password)
        )

        user = cur.fetchone()

        if user:

            session['user'] = user[1]

            return redirect('/dashboard')

        else:

            return "Invalid Email or Password"

    return render_template('login.html')


@app.route('/dashboard')
def dashboard():

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM items")

    items = cur.fetchall()

    return render_template('dashboard.html', items=items)

@app.route('/search')
def search():

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM items")

    items = cur.fetchall()

    return render_template('search.html', items=items)


@app.route('/add-item', methods=['GET', 'POST'])
def add_item():

    if request.method == 'POST':

        title = request.form['title']
        description = request.form['description']
        category = request.form['category']
        status = request.form['status']
        location = request.form['location']

        cur = mysql.connection.cursor()

        cur.execute(
            "INSERT INTO items(title,description,category,status,location) VALUES(%s,%s,%s,%s,%s)",
            (title, description, category, status, location)
        )

        mysql.connection.commit()
        cur.close()

        return redirect('/dashboard')

    return render_template('add_item.html')

@app.route('/logout')
def logout():

    session.clear()

    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=True)