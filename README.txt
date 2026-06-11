KUuza - Campus Marketplace

A web-based platform for campus trade and student side hustles at Kenyatta University.

Student  : Abigael Wambui Mbugua (J17/0983/2022)
Supervisor: Dr. Lucy Gitau
Year     : 2025/2026


INSTALLATION GUIDE

Prerequisites

Make sure the following are installed before you begin:

  - Python 3.10 or higher    (python.org/downloads)
  - Node.js 18 or higher     (nodejs.org)
  - PostgreSQL 14 or higher  (postgresql.org/download)


STEP 1 - Open the project folder

Extract the ZIP archive and open a terminal inside the "Campus Marketplace" folder.
You should see two subfolders: ku-marketplace-backend and ku-marketplace-frontend.


STEP 2 - Backend Setup

2.1  Navigate into the backend folder:

        cd ku-marketplace-backend

2.2  Create a Python virtual environment:

        python -m venv env

2.3  Activate the virtual environment:

        Windows:
            env\Scripts\activate

        macOS / Linux:
            source env/bin/activate

     You will see "(env)" at the start of your terminal prompt when active.

2.4  Install Python dependencies:

        pip install -r requirements.txt

2.5  Set up the PostgreSQL database:

     Open the PostgreSQL shell (psql) or pgAdmin and run:

        CREATE DATABASE campus_trade;
        CREATE USER campus_user WITH PASSWORD 'strongpassword';
        GRANT ALL PRIVILEGES ON DATABASE campus_trade TO campus_user;

     You can use a different database name, username, or password, but update
     the .env file in the next step to match.

2.6  Configure environment variables:

     Inside the ku-marketplace-backend folder, create a file named ".env"
     (with no other extension) and paste the following, filling in your values:

        DB_NAME=campus_trade
        DB_USER=campus_user
        DB_PASSWORD=strongpassword
        DB_HOST=localhost
        DB_PORT=5432

        GEMINI_API_KEY=your_google_gemini_api_key

        MPESA_CONSUMER_KEY=your_consumer_key
        MPESA_CONSUMER_SECRET=your_consumer_secret
        MPESA_SHORTCODE=174379
        MPESA_PASSKEY=your_passkey
        MPESA_CALLBACK_URL=your_public_callback_url
        MPESA_ENV=sandbox

        EMAIL_HOST_USER=your_gmail_address
        EMAIL_HOST_PASSWORD=your_gmail_app_password

     Notes:
       - For M-Pesa testing, use Safaricom Developer Portal sandbox credentials.
       - For MPESA_CALLBACK_URL, use ngrok to expose your local server:
             ngrok http 8000
         Then use the HTTPS URL it gives you, e.g.:
             https://xxxx.ngrok-free.app/api/transactions/mpesa_callback/
       - For Gmail, generate an App Password from your Google Account under
         Security > 2-Step Verification > App Passwords.

2.7  Apply database migrations:

     From inside the ku-marketplace-backend folder, navigate into config:

        cd config

     Then run:

        python manage.py makemigrations
        python manage.py migrate

2.8  Create an admin account:

        python manage.py createsuperuser

     Follow the prompts to enter your email, first name, last name, and password.

2.9  Start the backend server:

        python manage.py runserver

     The API will be available at http://127.0.0.1:8000/
     The admin panel will be at http://127.0.0.1:8000/admin/


STEP 3 - Frontend Setup

3.1  Open a new terminal window and navigate to the frontend folder.
     From the "Campus Marketplace" root folder:

        cd ku-marketplace-frontend

3.2  Install Node.js dependencies:

        npm install

3.3  Start the frontend development server:

        npm run dev

     The app will be available at http://localhost:5173/


STEP 4 - Access the System

  Student App    : http://localhost:5173/
  Backend API    : http://127.0.0.1:8000/api/
  Admin Panel    : http://127.0.0.1:8000/admin/

  To get started:
    1. Open http://localhost:5173/ in your browser.
    2. Register a new account with your email address.
    3. Verify your email using the OTP sent to your inbox.
    4. Browse listings, or complete seller verification to start selling.


TROUBLESHOOTING

  Cannot connect to database
    Make sure PostgreSQL is running and the DB_* values in your .env are correct.

  ModuleNotFoundError when starting the server
    Make sure your virtual environment is activated (see Step 2.3).

  M-Pesa STK Push not triggering
    Your MPESA_CALLBACK_URL must be publicly accessible. Run ngrok http 8000
    and update the URL in your .env file.

  OTP email not received
    Check EMAIL_HOST_USER and EMAIL_HOST_PASSWORD in .env. Use a Gmail App
    Password, not your regular Gmail password.

  Frontend cannot reach the backend
    Make sure the backend is running on port 8000 and CORS is configured to
    allow http://localhost:5173 in the Django settings.