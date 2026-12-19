# Prasanna P. - Portfolio (Flask + MySQL)

## Run locally (Windows 11)
1. Start WAMP (icon must be green). Default MySQL user is `root` with no password.
2. Open this folder in VS Code, then a terminal:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python app.py
   ```
3. Open http://127.0.0.1:5000
   The database `portfolio_db` and table `messages` are created automatically
   (or import `schema.sql` in phpMyAdmin).
4. Send a test message, then check phpMyAdmin -> portfolio_db -> messages.

## Edit your content
- Text, links, skills, projects, certificates: `data.py`
- Profile photo: save as `static/images/profile.jpg`, then in `static/css/style.css` add
  `.photo{background-image:url(../images/profile.jpg)}` and remove the placeholder text in `templates/index.html`
- Resume: save as `static/files/resume.pdf`
- Passwords/config: `.env` (never upload it)

## Deploy free on PythonAnywhere
1. Create a free account, open Databases tab, set a MySQL password and create `yourname$portfolio_db`.
2. Upload this folder (Files tab or `git clone`). In a Bash console: `pip install --user -r requirements.txt`.
3. Web tab -> Add new web app -> Flask. Set the source folder and WSGI file to
   `from app import app as application`.
4. Create `.env` on the server with DB_HOST (shown on the Databases tab), DB_USER, DB_PASSWORD, DB_NAME=yourname$portfolio_db.
5. Reload the web app.
