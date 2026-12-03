# 💄 makeup_project

A beautifully designed **portfolio website** for a professional makeup artist. Built using **Python, Django, Bootstrap, and HTML**, this site showcases services, a contact form, a gallery, and other relevant details — all in one elegant web interface.

---

![My Site Banner](https://i.postimg.cc/3xmTtNSf/shamblen-studios-xw-M61-TPMl-Yk-unsplash.jpg)


> 🎥 **Demo Video:** 
[click here](https://github.com/user-attachments/assets/fc744e9b-58c9-4eb7-bb79-8ace3720f935)



---

## 📌 Features

- 🖼️ Image gallery showcasing makeup looks
- 📞 Contact page with form submission
- 💼 Services section for detailing packages
- 📱 Responsive design using Bootstrap
- 🔐 Django Admin panel for easy content management

---

## 🛠️ Tech Stack

| Layer        | Technology             |
|--------------|------------------------|
| **Backend**  | Python, Django 4.x     |
| **Frontend** | Bootstrap 5, HTML5, CSS3 |
| **Database** | SQLite (`db.sqlite3`)  |
| **Others**   | Django Admin, Form Handling

---


---

## ⚙️ Installation & Local Setup

```bash
# Clone the repository
git clone https://github.com/ankit1350/makeup_project.git
cd makeup_project

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate     # On Linux/Mac
venv\Scripts\activate        # On Windows

# Install pinned dependencies
pip install -r requirements.lock

# Configure local environment (copy .env.example to .env, replace the key,
# then export its values)
cp .env.example .env
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
set -a
. ./.env
set +a

# Run migrations
python manage.py migrate

# Start the development server
python manage.py runserver
```

On Windows PowerShell, set the values from `.env` in the current terminal before
running Django; `.env` is a template and is not loaded automatically. Never use
the example value as a production secret.

## Project layout

- `makeup_project/` contains Django project configuration and root URL routing.
- `portfolio/` contains the portfolio pages, contact model, templates, and tests.
- `staticfiles/` contains collected static assets, including Django admin assets.
- `db.sqlite3` is the local SQLite database; Django migrations create its schema.

The site uses SQLite by default and does not require an external service for local
development or tests.

## Tests

Run the Django test suite and system checks with:

```bash
python manage.py check
python manage.py test
```

`requirements.txt` lists the direct dependencies. Install the fully pinned
`requirements.lock` for repeatable local, CI, and Render builds. Regenerate it
after updating dependencies with `pip-compile --output-file=requirements.lock requirements.txt`.

