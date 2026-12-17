# Learning Log

A web application for keeping a personal journal of learning topics and entries.
Built as part of the *Python Crash Course* book 
by Eric Matthes (Chapter 18–20 project).

## About

This is a Django project that allows users to create topics and write short 
entries about what they are learning. It includes user authentication, 
Bootstrap styling, custom 404/500 error pages, and is deployed on PythonAnywhere
(https://coding4fun.pythonanywhere.com/)

## Changes from the original book project

- Deployed on **PythonAnywhere** instead of Platform.sh (as in the book).
- Some adjustments made with AI assistance during development and deployment.

## Local setup

```bash
git clone https://github.com/Code4Fun-dev/learning_log.git
cd learning_log
python -m venv ll_env
ll_env\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
