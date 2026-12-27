# Dealership review data

This application stores dealerships and reviews in the Django SQLite database. The records in the fixture are fictional educational examples, not customer feedback or real dealership information.

Run the following commands from the repository root after installing server/requirements.txt:

    python server/manage.py migrate
    python server/manage.py loaddata dealership_demo
    python server/manage.py runserver

Retrieve dealership 1 reviews using:

    curl http://127.0.0.1:8000/djangoapp/reviews/1
