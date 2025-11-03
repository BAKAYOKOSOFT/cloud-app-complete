from flask import Flask, render_template, request
import psycopg2
import os
app = Flask(__name__, template_folder='../templates')
def get_db():
	conn = psycopg2.connect(
	host=os.getenv('DB_HOST', 'db'),
	database=os.getenv('DB_NAME', 'cloudapp'),
	user=os.getenv('DB_USER', 'postgres'),
	password=os.getenv('DB_PASSWORD', 'postgres')
	)
	return conn
@app.route('/')
def index():
	try:
		conn = get_db()
		cur = conn.cursor()
		cur.execute('SELECT version();')
		db_version = cur.fetchone()
		cur.close()
		conn.close()
		return render_template('index.html',
		status='Connected',
		db_version=db_version[0])
	except Exception as e:
		return render_template('index.html',
		status='Error',
		error=str(e))
if __name__ == '__main__':
	app.run(host='0.0.0.0', port=5000, debug=True)
