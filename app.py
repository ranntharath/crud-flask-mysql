from flask import Flask, render_template, request, redirect
from config import get_db
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("homepage.html")



@app.route("/products")
def products():
    conn = get_db()
    cursor = conn.cursor()
    query = "SELECT * FROM `products`"
    cursor.execute(query)
    products = cursor.fetchall()
    return render_template("products.html", products=products)

@app.route("/show")
def show():
    return render_template("add_product.html")

@app.route("/create", methods=['POST'])
def create():
    conn = get_db()
    cursor = conn.cursor()
    
    name = request.form['name']
    price = request.form['price']
    stock = request.form['stock']
    
    query = "INSERT into products (name, price, stock) VALUE (%s, %s, %s)"

    cursor.execute(query,(name, price, stock))
    conn.commit()
    return redirect("products")

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db()
    cursor = conn.cursor()
    query = "DELETE FROM products WHERE id = %s"
    cursor.execute(query, (id,))
    conn.commit()
    return redirect("/products")

@app.route('/show-edit/<int:id>')
def show_edit(id):
    conn = get_db()
    cursor = conn.cursor()
    query = "SELECT * FROM products WHERE id =%s"
    cursor.execute(query,(id,))
    product = cursor.fetchone()
    return render_template("edit.html", product = product)

@app.route('/update/<int:id>', methods=["POST"])
def update(id):
    conn = get_db()
    cursor = conn.cursor()
    name = request.form['name']
    price = request.form['price']
    stock = request.form['stock']
    query = """
        UPDATE products SET 
        name=%s ,
        price=%s,  
        stock = %s
        WHERE id = %s
        """
    cursor.execute(query,(name,price, stock, id))
    conn.commit()
    return redirect('/products')


if __name__ == "__main__":
    app.run(debug=True)