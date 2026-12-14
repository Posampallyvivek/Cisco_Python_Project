# Cisco_Python_Project
Country Report using wed scrapping and visualization.

# Countries Data Dashboard

This project collects country data, stores it in SQLite, exposes it through a
FastAPI service, and visualizes population and area. A UDP client fetches the
API data and sends it as CSV to a local UDP server.

## Requirements

- Python 3.10 or later
- FastAPI, Uvicorn, pandas, requests, Beautiful Soup, seaborn, and matplotlib

From a PowerShell terminal in the project directory, create an environment and
install the dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install fastapi uvicorn pandas requests beautifulsoup4 seaborn matplotlib
```

Run the following commands from the project directory: the database and CSV
paths are relative to the current working directory.

## Run the project

1. Start the API:

   ```powershell
   .\.venv\Scripts\python.exe -m uvicorn fastapi_routes:app --host 127.0.0.1 --port 8000
   ```

   Open `http://127.0.0.1:8000/docs` for the interactive API documentation.
   The API creates the countries table if it does not exist, but it does not
   populate it.

2. In a second terminal, start the UDP server:

   ```powershell
   .\.venv\Scripts\python.exe Server.py
   ```

3. In a third terminal, fetch the countries and send them to the UDP server:

   ```powershell
   .\.venv\Scripts\python.exe Client.py
   ```

   The server writes the data to `received_data.csv`, replacing any existing
   file of that name. HTTP uses TCP and the server uses UDP, so both can use
   port 8000.
   '''
    find the process id of the process using the port
    netstat -ano | findstr :8000
 
    to kill the process using process id (PID):
    taskkill /PID <PID> /F
    '''

5. Open the dashboard:

   ```powershell
   .\.venv\Scripts\python.exe Visualize_data.py
   ```

   The figure combines a population-versus-area scatter plot with the top ten
   countries by population and by area. Close the window to exit.

Stop the API and UDP server with `Ctrl+C` in their respective terminals.

## Populate the database

The project includes `countries.db`. To populate a new, empty database from
[Scrape This Site](https://www.scrapethissite.com/pages/simple/), run:

```powershell
.\.venv\Scripts\python.exe database_creation.py
```

This requires internet access. Do not run it against an already populated
database: country names are primary keys, so duplicate inserts will fail.

## API endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/countries` | List countries |
| GET | `/countries/{name}` | Find a country by name |
| POST | `/countries` | Add a country |
| PUT | `/countries/{name}` | Update a country's fields |
| DELETE | `/countries/{name}` | Delete a country |

POST accepts `name`, `capital`, `population`, and `area` as query parameters.
PUT accepts any of `capital`, `population`, and `area` as query parameters.

## Project files

- `scrap_countries.py`: retrieves country information from the source website.
- `database_creation.py`: creates and populates the SQLite table.
- `CRUD_Operation.py`: database operations.
- `fastapi_routes.py`: API routes.
- `Client.py`: fetches API data and sends a CSV datagram.
- `Server.py`: receives the datagram and writes the CSV.
- `Visualize_data.py`: displays the dashboard.

The UDP client sends the entire CSV in one datagram and rejects data larger
than 65,507 bytes. UDP delivery is not guaranteed; use a reliable transfer
method such as HTTP or TCP for larger files or guaranteed delivery.
