# books-by-aaron

Welcome to books-by-aaron! This is my personal Django project showing various books I've read in the past. The purpose of this project is to showcase my skills using Django.

The main page features a sortable and searchable table of five books that I have added (see setup instructions below) using the [DataTables library](https://datatables.net). Each book page features information about the author, genre, publisher, ISBN, publication data, description, and page count of the book.

Both pages use Bootstrap.

## Setup

### 1. Clone this project "books-by-aaron"
### 2. Ensure Python and Django are installed
### 3. Create and activate Python virtual environment
```bash
python -m venv venv
```

On Windows:
```bash
venv\Scripts\activate.bat 
```
On Mac:
```bash
source venv/bin/activate 
```

### 3. Navigate to Project Directory & Install dependencies
```bash
cd books_by_aaron
pip install -r requirements.txt
```

### 4. Load sample data
This project includes five sample books with cover image, author, genre, and publisher information that you can populate in the database. Additionally, you may choose to add books of your own via the admin page.

```bash
python manage.py migrate
python manage.py loaddata books_data.json
```
### 5. Run development server
```bash
python manage.py runserver
```
### 6. View the application
The application should be available to browse at http://127.0.0.1:8000/

## TODOs if I had more time
- Provide a button linking each book to Goodreads for more info
