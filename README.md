# My Django Website

A personal portfolio website built with Django, featuring services, portfolio showcase, and contact functionality.

## Features

- **Home Page** - Welcome section with overview
- **About Page** - Personal information and background
- **Services** - List of services offered (CCTV Installation, Graphic Design, E-Commerce, Smart Construction)
- **Portfolio** - Showcase of previous work with images
- **Contact** - Contact form to send messages (admin can view in Django admin panel)

## Tech Stack

- **Backend**: Django 4.x
- **Frontend**: HTML, CSS, JavaScript
- **Database**: SQLite3 (default)
- **Deployment**: Ready for deployment on PythonAnywhere, Heroku, or other platforms

## Setup Instructions

### Prerequisites

- Python 3.8+
- Django 4.x

### Installation

1. Clone the repository:
   
```
bash
   git clone https://github.com/victorjuniormunene/my-website.git
   cd my-website
   
```

2. Create a virtual environment:
   
```
bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
```

3. Install dependencies:
   
```
bash
   pip install django
   
```

4. Run migrations:
   
```
bash
   python manage.py migrate
   
```

5. Create a superuser (admin):
   
```
bash
   python manage.py createsuperuser
   
```

6. Run the development server:
   
```
bash
   python manage.py runserver
   
```

7. Visit `http://127.0.0.1:8000/` in your browser

## Admin Panel

Access the admin panel at: `http://127.0.0.1:8000/admin/`

- View contact messages submitted by users
- Manage site content

## Project Structure

```
my-website/
├── portfolio/          # Django project settings
├── pages/              # Main app with models, views, admin
├── static/             # CSS, JS, images
├── templates/          # HTML templates
├── db.sqlite3         # SQLite database
├── manage.py          # Django management script
└── .gitignore         # Git ignore file
```

## License

MIT License
