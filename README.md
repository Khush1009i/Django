# Django Web App - First Project

This is a simple Django web application designed to demonstrate the basics of Django, including models, views, forms, and URL routing. Ideally suited for managing restaurant reservations and menu items.

## 🚀 Features

- **Menu Management**: Define and store menu items with names and prices.
- **Reservation System**: 
  - A form-based interface to create new reservations.
  - Stores guest details (First Name, Last Name, Guest Count, Date, Comments).
- **Example Views**:
  - Function-Based View (FBV) example.
  - Class-Based View (CBV) example.

## 📂 Project Structure

- **firstproject/**: The main project configuration.
- **firstapp/**: The core application containing:
  - `models.py`: Definitions for `MenuItem` and `Reservation`.
  - `views.py`: Logic for handling requests (e.g., `hello_wrold`, `HelloKhush`, `home`).
  - `forms.py`: `ReservationForm` for handling user input.
  - `urls.py`: App-specific URL routing.

## 🛠️ Prerequisites

- [Python 3.x](https://www.python.org/downloads/)
- [Pipenv](https://pipenv.pypa.io/en/latest/) (recommended) or `pip`

## 📦 Installation & Setup

1.  **Navigate to the project directory**:
    ```bash
    cd "c:/Users/KHUSH SONI/OneDrive/Desktop/django web app"
    ```

2.  **Install Dependencies**:
    Using Pipenv:
    ```bash
    pipenv install
    pipenv shell
    ```
    Or using pip directly (if a `requirements.txt` existed, otherwise ensure Django is installed):
    ```bash
    pip install django
    ```

3.  **Apply Migrations**:
    Initialize the database and apply the defined models:
    ```bash
    cd firstproject
    python manage.py migrate
    ```

4.  **Run the Development Server**:
    Start the local server to view the application:
    ```bash
    python manage.py runserver
    ```

## 🔗 Usage & Endpoints

Once the server is running (usually at `http://127.0.0.1:8000/`), you can access the following:

- **Admin Panel**: `http://127.0.0.1:8000/admin/`
  - Manage all models and data.
  
- **Reservation Form**: `http://127.0.0.1:8000/app/reservation`
  - View and submit the reservation form.

- **Function View Example**: `http://127.0.0.1:8000/app/function`
  - Returns a simple "hello World" response.

- **Class-Based View Example**: `http://127.0.0.1:8000/app/class`
  - Returns a simple "Hello Khush" response.

## 📝 Models

### MenuItem
- `name`: Name of the dish/item.
- `price`: Price of the item.

### Reservation
- `first_name`: Guest's first name.
- `last_name`: Guest's last name.
- `guest_count`: Number of guests.
- `reservation_time`: Date of reservation (auto-set).
- `comments`: Additional notes or requests.
