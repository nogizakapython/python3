from db import get_conn
from flask import Flask, render_template, request, redirect, url_for, abort
from datetime import date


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
        name = request.form.get("name", "").strip()
        dept = request.form.get("dept", "").strip()
        #　入力チェック処理(名前と部署を必須で入力する)
        if not name or not dept:
            return render_template('new.html',error = "氏名と部署は必須です"),400
        
        conn = get_conn()
        try:
            conn.execute(
                "INSERT INTO employees(name,dept) "
                "VALUES(?,?)",
                (request.form["name"],request.form["dept"])
            )
            conn.commit()
        finally:    
            conn.close()
        return redirect("/")
    return render_template("new.html", error="")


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


@app.route("/delete/select", methods=["GET", "POST"])
def select_delete_employee():
    if request.method == "POST":
        # 選択されたIDを整数として取得する
        employee_id = request.form.get("id", type=int)

        if employee_id is None or employee_id <= 0:
            abort(400, description="削除するIDを選択してください。")

        # 既存の削除処理を呼び出す
        return delete_employee(employee_id)

    # 選択肢に表示する従業員を取得する
    conn = get_conn()
    try:
        rows = conn.execute(
            "SELECT id, name, dept "
            "FROM employees ORDER BY id"
        ).fetchall()
    finally:
        conn.close()

    return render_template("delete_select.html", rows=rows)

@app.route("/update", methods=["GET", "POST"])
def update_employee():
    if request.method == "GET":
        # プルダウン用にIDと氏名を取得
        conn = get_conn()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT ID, [name],[dept],[hire_date] FROM Employees ORDER BY ID"
            )
            employees = cursor.fetchall()

            return render_template(
                "update.html",
                employees=employees
            )
        finally:
            conn.close()

    # POST：HTMLフォームから値を受け取る
    employee_id = request.form.get("id", "").strip()
    name = request.form.get("name", "").strip()
    dept = request.form.get("dept", "").strip()
    hire_date_text = request.form.get("hire_date", "").strip()

    if not employee_id or not name or not dept or not hire_date_text:
       
        return f"すべての項目の入力は必須です", 400
    
    try:
        employee_id = int(employee_id)
        hire_date = date.fromisoformat(hire_date_text)
    except ValueError:
        return "IDまたは入社日の形式が正しくありません。", 400

    conn = get_conn()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE Employees
            SET [name] = ?, dept = ?, hire_date = ?
            WHERE ID = ?
            """,
            (name, dept, hire_date, employee_id)
        )

        if cursor.rowcount == 0:
            conn.rollback()
            return "指定されたIDのデータが見つかりません。", 404

        conn.commit()
    finally:         
        conn.close()
    
    return render_template("update.html")
    


if __name__ == "__main__":
    app.run(debug=True)
        