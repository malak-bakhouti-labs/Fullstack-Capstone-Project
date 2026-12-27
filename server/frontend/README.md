# React frontend

From the repository root, run npm install and build the frontend:

    cd server/frontend
    npm ci
    npm run build
    cd ../..
    python server/manage.py migrate
    python server/manage.py runserver

Open http://127.0.0.1:8000/register/ to create an account. The form uses Django session CSRF protection, server-side validation and hashed passwords.
