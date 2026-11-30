# Flask Task Manager

A simple task manager web app built with Flask and Jinja2 templates. Add tasks, move them through different statuses, and clear the list when you're done.

## Features

- Add a new task with a title
- View all tasks in a numbered table
- Change a task's status with the **Next** button (shown as a colored badge)
- Clear all tasks in one click

## Tech Stack

- Python 3
- Flask (Blueprints, Jinja2 templates)
- HTML / CSS

## Project Structure

```
flask-proj-1/
├── app/
│   ├── templates/
│   │   ├── base.html
│   │   └── tasks.html
│   └── ...
├── .gitignore
└── README.md
```

## Routes

| Route | Method | Description |
|-------|--------|-------------|
| `tasks.add_tasks` | POST | Add a new task |
| `tasks.toggle_task` | POST | Move a task to its next status |
| `tasks.clear_tasks` | POST | Delete all tasks |

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/flask-proj-1.git
cd flask-proj-1
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install flask
```

If the project has a `requirements.txt`, use `pip install -r requirements.txt` instead.

### 4. Run the app

```bash
flask run
```

Then open http://127.0.0.1:5000 in your browser.

## Usage

1. Type a task in the **New Task** box and click **Add**.
2. Click **Next** on a task to change its status.
3. Click **Clear All Tasks** to remove everything.

## Author

YOUR_NAME# Flask Task Manager

A simple task manager web app built with Flask and Jinja2 templates. Add tasks, move them through different statuses, and clear the list when you're done.

## Features

- Add a new task with a title
- View all tasks in a numbered table
- Change a task's status with the **Next** button (shown as a colored badge)
- Clear all tasks in one click

## Tech Stack

- Python 3
- Flask (Blueprints, Jinja2 templates)
- HTML / CSS

## Project Structure

```
flask-proj-1/
├── app/
│   ├── templates/
│   │   ├── base.html
│   │   └── tasks.html
│   └── ...
├── .gitignore
└── README.md
```

## Routes

| Route | Method | Description |
|-------|--------|-------------|
| `tasks.add_tasks` | POST | Add a new task |
| `tasks.toggle_task` | POST | Move a task to its next status |
| `tasks.clear_tasks` | POST | Delete all tasks |

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/flask-proj-1.git
cd flask-proj-1
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install flask
```

If the project has a `requirements.txt`, use `pip install -r requirements.txt` instead.

### 4. Run the app

```bash
flask run
```

Then open http://127.0.0.1:5000 in your browser.

## Usage

1. Type a task in the **New Task** box and click **Add**.
2. Click **Next** on a task to change its status.
3. Click **Clear All Tasks** to remove everything.

## Author

YOUR_NAME
