import boto3, pymysql
from flask import Flask, request, redirect, render_template_string

HOST = "database-1.c90miyo6iocx.ap-south-1.rds.amazonaws.com"

def db():
    token = boto3.client("rds", region_name="ap-south-1").generate_db_auth_token(
        DBHostname=HOST, Port=3306, DBUsername="app_user")
    return pymysql.connect(host=HOST, user="app_user", password=token,
        database="appdb", autocommit=True,
        ssl_ca="/home/ec2-user/global-bundle.pem",
        ssl_verify_cert=True, ssl_verify_identity=True)

with db() as c, c.cursor() as q:
    q.execute("CREATE TABLE IF NOT EXISTS notes (id INT AUTO_INCREMENT PRIMARY KEY, note VARCHAR(100))")

PAGE = """<meta name="viewport" content="width=device-width">
<h2>Secure RDS Notes</h2>
<form method="post"><input name="note" maxlength="100" required>
<button>Save</button></form>
<ul>{% for r in rows %}<li>{{ r[0] }}</li>{% endfor %}</ul>"""

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    with db() as c, c.cursor() as q:
        if request.method == "POST":
            q.execute("INSERT INTO notes (note) VALUES (%s)", (request.form["note"][:100],))
            return redirect("/")
        q.execute("SELECT note FROM notes ORDER BY id DESC LIMIT 20")
        return render_template_string(PAGE, rows=q.fetchall())

app.run(host="0.0.0.0", port=80)
[ec2-user@ip-10-0-3-63 ~]$ 
