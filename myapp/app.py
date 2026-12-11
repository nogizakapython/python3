from flask import Flask,render_template
from db import get_conn
from flask import request, redirect
from flask import render_template, redirect, url_for, abort

app = Flask(__name__)

@app.route("/")
def index():
    conn = get_conn()
    rows = conn.execute(
        "SELECT id,name,dept,hire_date "
        "FROM employees ORDER BY id"
    ).fetchall()
    conn.close()

    return render_template("index.html",rows=rows)


@app.route("/new", methods=["GET","POST"])
def new():
    if request.method == "POST":
        conn = get_conn()
        conn.execute(
            "INSERT INTO employees(name,dept) "
            "VALUES(?,?)",
            (request.form["name"],request.form["dept"])
        )
        conn.commit()
        conn.close()
        return redirect("/")
    return render_template("new.html")


@app.route('/delete/<int:id>', methods=['POST'])
def delete_employee(id):

    conn = get_conn()

    try:
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM employees WHERE id = ?",
            (id,)
        )

        conn.commit()

    except Exception:
        conn.rollback()
        app.logger.exception("削除処理に失敗しました")
        raise

    finally:
        conn.close()

    return redirect(url_for('index'))


if __name__ == "__main__":
    app.run(debug=True)
        