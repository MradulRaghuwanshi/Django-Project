# Django POS Project

A Django-based Point of Sale and inventory management system with:

- Product and category management
- POS scanning and checkout
- E-commerce shopping and cart features
- Worker login and ticket management
- Customer and item analytics
- QR-code and receipt generation

## Local setup

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Main pages

- Home: `/`
- Admin portal: `/admin-portal/`
- Employee login: `/worker-login/`
- Customer shop: `/shop/`
- POS scan portal: `/scan-portal/`

## Deployment note

GitHub Pages can host only static HTML/CSS/JavaScript. This project requires a Django server and SQLite/database support, so it needs a Django hosting platform such as Render, Railway, PythonAnywhere, or Azure App Service.
