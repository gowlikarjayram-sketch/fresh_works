from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# Database connection
db = mysql.connector.connect(
    host='localhost',
    user='root',
    password='jayram8055',
    database='flask1'
)

@app.route('/')
def index():
    return  render_template('index.html')

@app.route('/about')
def about():
    return 'About Page'

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/services')
def services():
    return 'Services Page'

if __name__ == '__main__':
    app.run(debug=True)




@app.route('/test-db')
def test_db():
    cursor = db.cursor()
    cursor.execute('SELECT 1')
    return "Database connection successful!"


@app.route('/add', methods=['POST'])
def add_item():

    # collection of data from the form

    name = request.form['name']
    description = request.form['description']

    # inserting data into the database
    

    cursor = db.cursor()
    cursor.execute('INSERT INTO items (name, description, price) VALUES (%s, %s, %s)', (name, description, 0))
    db.commit()

    return 'Item added successfully!'

if __name__ == '__main__':
    app.run(debug=True)






    