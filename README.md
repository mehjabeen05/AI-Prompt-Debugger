# AI Prompt Debugger

AI Prompt Debugger is a web-based tool that analyzes prompts used in generative AI models and suggests improvements to generate better outputs.

The tool identifies issues like short prompts, missing style descriptions, and missing lighting details, and automatically generates an improved prompt.

---

## Features

* Prompt analysis
* Prompt quality scoring
* Issue detection (style, lighting, length)
* Automatic prompt improvement
* FastAPI backend
* Web-based user interface

---

## Tech Stack

Backend

* Python
* FastAPI

Frontend

* HTML
* Tailwind CSS
* JavaScript

---

## Project Structure

```
AI-Prompt-Debugger
│
├── backend
│   ├── main.py
│   ├── analyzer.py
│   ├── scorer.py
│   └── improver.py
│
├── frontend
│   └── index.html
│
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```
git clone https://github.com/mehjabeen05/AI-Prompt-Debugger.git
```

Go to project folder:

```
cd AI-Prompt-Debugger
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Run the Backend

Go to backend folder:

```
cd backend
```

Run FastAPI server:

```
uvicorn main:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

---

## Run Frontend

Open the frontend file in browser:

```
frontend/index.html
```

Or use VS Code Live Server.

---

## Example

Input prompt:

```
dragon flying
```

Output:

```
Score: 0
Issues: Prompt is too short, Lighting missing, Style missing
Improved Prompt:
cinematic dragon flying, dramatic lighting, ultra realistic, 4k photography
```

---

## Future Improvements

* AI image generation using Stable Diffusion
* Prompt quality visualization
* Image comparison between original and improved prompts
* React-based dashboard

---

## Author

Mehjabeen


