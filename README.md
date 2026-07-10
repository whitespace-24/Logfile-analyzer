# Log File Analysis

A web-based log analysis tool built using **Flask, Bash, and Python** that parses Apache log files, converts them into a structured CSV format, provides interactive filtering, and visualizes log statistics through charts.

## Features

- 📂 Upload and validate Apache `.log` files
- 🔄 Convert log files into structured CSV format
- 📊 Display parsed logs in a searchable table
- 📅 Filter logs by custom date range
- 📈 Generate interactive visualizations:
  - Events Over Time (Line Chart)
  - Log Level Distribution (Pie Chart)
  - Event Code Distribution (Bar Chart)
- ⬇️ Download complete or filtered CSV files
- ⚠️ Custom error pages for invalid uploads and malformed log files

---

## Tech Stack

- **Backend:** Flask (Python)
- **Frontend:** HTML, CSS, JavaScript
- **Scripting:** Bash (`awk`, shell scripts)
- **Data Processing:** NumPy
- **Visualization:** Matplotlib

---

## Project Structure

```
.
├── app.py
├── templates/
│   ├── upload.html
│   ├── display.html
│   ├── plots.html
│   ├── invalid.html
│   ├── notlog.html
│   └── fnotf.html
├── static/
├── uploads/
├── bash_scripts/
│   ├── validate.sh
│   └── filter.sh
├── plotting/
│   ├── log_plots.py
│   └── __init__.py
└── README.md
```

---

## How It Works

1. Upload an Apache `.log` file.
2. The uploaded file is validated using a Bash script.
3. The log is parsed and converted into a CSV file.
4. Parsed logs are displayed in a tabular format.
5. Users can:
   - Filter logs by date range
   - Download filtered/full CSV
   - View graphical analysis of the logs

---

## Installation

### Clone the repository

```bash
git clone https://github.com/your-username/log-file-analysis.git
cd log-file-analysis
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the virtual environment

**Windows**

```bash
.venv\Scripts\activate
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## Supported Log Format

The application is designed to work with **Apache log files**.

Only files with the `.log` extension are accepted.

---

## Visualizations

The application generates three different plots:

- **Line Chart** – Number of events over time
- **Pie Chart** – Distribution of log levels
- **Bar Chart** – Frequency of event codes

Charts automatically update when date filters are applied.

---

## Error Handling

The application provides dedicated error pages for:

- Uploading non-`.log` files
- Invalid log formats
- Missing file uploads

---

## Learning Outcomes

This project helped in gaining practical experience with:

- Flask web development
- Bash scripting and `awk`
- Parsing Apache log files
- Data visualization using Matplotlib
- File handling and CSV processing
- Date-based filtering and backend integration

---

## Future Improvements

- Support additional log formats (Nginx, System Logs)
- Interactive charts using Plotly
- Search and keyword filtering
- User authentication
- Dashboard with real-time log monitoring
- Database integration for persistent storage

---

## License

This project was developed as part of the **CS104 Course Project** at **IIT Bombay**.
