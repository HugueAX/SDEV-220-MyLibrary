# MyLibrary

This programs allows a user to catalogue and track books in a personal library.  

## Description

The overall purpose of this system will be to allow Users to keep track of and organize their personal libraries. 
Users will be able to upload the contents of their Libraries and keep track of any books loaned to friends or family.  
The User will be able to add any new books they accumulate and mark any books lost, damaged, or unreturned as unavailable.
This system is only for the User to keep track of and update their Library environment.

## Requirements

-Python 3.10 or newer
-Django 5.2.12 or newer

## Setup

Clone the repository and open a terminal in the folder that contains this README to run these commands.

Create and activate a virtual environment:
Windows:
python -m venv venv
venv\Scripts\activate

macOS / Linux:
python3 -m venv venv
source venv/bin/activate

Install dependencies:
pip install django

Apply database migrations:
python manage.py migrate

## How to Run

Run the development server:
python manage.py runserver

Access the app:
Open your browser and go to http://127.0.0.1:8000/ (or http://127.0.0.1:8000/admin/ for the admin panel).

## How to Use

The Homepage will present you with a list of current books in the library catalogue, listed alphabetically by author
and showing their current availability.  The search bar above the list allows you to search the catalogue by title or author
and includes partial matches.  Clicking on a book brings you to the books page where you can edit any of the books details, 
including its current availability. The changes are saved by clicking the Save button under the form.  Clicking the MyLibrary 
title at the top of the page returns you to the Homepage. the Plus sign on the top right of the page allows you to add new books
to the catalogue.

## Project Structure

sdev-220-mylibrary/
├── README.mc
├── requirements.txt
├── mylibrary/
├──manage.py
├──db.sqlite3
├── library/
  └── migrations/
  └──templates/
  └──admin.py
  └──forms.py
  └──models.py
  └──urls.py
  └──views.py

## File paths

library/ holds the main application logic and contains the templates folder that holds the HTML templates, including
base.html, book_detail.html, book_edit.html, and book_list.html. Forms.py contains the Django forms for adding/editing books.
models.py holds the database models. urls.py has the app-level URL routing. views.py handles the requests and business logic.
mylibrary/ has the project configuration and settings. the db.sqlite3 is the local SQLite database.

## Student information

- Name: Raven Chason
- Course: SDEV 220
- Date: 12/19/2026



