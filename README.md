# Job Application Tracker

Track job applications, company names, interview dates and statuses. Data is stored in `applications.json` next to the code. Use it from the
command line or from the web app below.

## Web app

```bash
cd job-application-tracker
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser. The web app covers adding and editing applications, filtering by status, and a list of upcoming interviews. Set
the `PORT` environment variable to run on a different port.

## Requirements

- Python 3.12+
- Flask (for the web app only; see `requirements.txt`)

## Command line

```bash
cd job-application-tracker
python3 jobs.py --help
```

## Commands

### Add a record

```bash
python3 jobs.py add --company "Acme Corp" --role "Python Developer" --location Karachi --applied-date 2026-11-27
```

### List records

```bash
python3 jobs.py list
python3 jobs.py list --search "keyword"
python3 jobs.py list --status interview
python3 jobs.py interviews
```

### Show one record

```bash
python3 jobs.py show 1
```

### Edit a record

```bash
python3 jobs.py edit 1 --status interview --interview-date 2026-12-05
```

### Delete a record

```bash
python3 jobs.py delete 1
```

### Statistics

```bash
python3 jobs.py stats
```

### Upcoming interviews

```bash
python3 jobs.py interviews
```


## Data

Records are saved in `applications.json` in this folder. Each record has an id,
the fields listed above, and a creation date. The file ships with a
small set of clearly-labelled demo records so the interface is not
empty on first run; delete them from the web UI or with
`python3 jobs.py delete <id>` to start fresh.
