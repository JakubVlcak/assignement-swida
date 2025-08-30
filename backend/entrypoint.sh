#!/bin/bash
python manage.py migrate --noinput
python manage.py collectstatic
python manage.py populate_mock_data
python manage.py runserver 0.0.0.0:8000