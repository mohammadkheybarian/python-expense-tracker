from flask import Flask , render_template 
from flask import request,redirect,url_for
from database import create_table,add_transaction as save_transactions , get_transactions,get_connection
app = Flask(__name__)
create_table()
@app.route("/")
def home():
    transactions = get_transactions()
    total_income = sum(t[2] for t in transactions if t[1] == "income")
    total_expense = sum(t[2] for t in transactions if t[1] == "expense")
    balance = total_income - total_expense
    return render_template("index.html",transactions=transactions,total_income=total_income,total_expense=total_expense,balance=balance)
@app.route("/add",methods=["POST"])
def add_transaction():
    transaction_type = request.form["type"]
    amount = request.form['amount']
    category = request.form['category']
    description = request.form["description"]
    save_transactions(
        transaction_type,
        amount,
        category,
        description
    )
    return redirect(url_for("home"))
@app.route("/delete/<int:transaction_id>")
def delete_transaction(transaction_id):
    connection = get_connection()
    connection.execute("DELETE FROM transactions WHERE id= ?",(transaction_id,))
    connection.commit()
    connection.close()
    return redirect(url_for("home"))
if __name__ == "__main__":
    app.run(debug=True)