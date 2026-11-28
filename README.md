# Explore Together – Live GPS Location Sharing System

Explore Together is a web-based GPS location-sharing application built using Python Flask, HTML, CSS and JavaScript. It allows users to voluntarily share their device's GPS coordinates and view the latest shared location on an interactive map.

## Features

- Live GPS location sharing with browser permission.
- Start and Stop location-sharing controls.
- Flask backend to receive GPS coordinates.
- Interactive map using Leaflet.js.
- OpenStreetMap integration.
- Password-protected access.
- Responsive dark-themed website design.

## Technologies Used

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- Browser Geolocation API
- Leaflet.js
- OpenStreetMap
- Cloudflare Tunnel

## Project Structure

```text
Live-GPS-Tracker/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── templates/
    └── index.html
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/samsolomon121/explore-together.git
```

### 2. Open the project folder

```bash
cd explore-together
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the password

For Windows Command Prompt:

```cmd
set GPS_PASSWORD=your_private_password
```

Use your own private password. Never publish it.

### 5. Start the Flask server

```bash
python app.py
```

### 6. Open the application

Visit:

```text
http://127.0.0.1:5000
```

For remote access, configure an HTTPS tunnel such as Cloudflare Tunnel.

## Screenshots

### 1. Main Page
![Main Page](screenshots/01-main-page.png)

### 2. Location Sharing
![Location Sharing](screenshots/02-location-sharing.png)

### 3. Map View
![Map View](screenshots/03-map-view.png)

## How It Works

1. The user opens the website.
2. The browser requests location permission.
3. The user chooses to start location sharing.
4. JavaScript obtains GPS coordinates using the Geolocation API.
5. Coordinates are sent to the Flask backend using HTTP POST requests.
6. Flask stores the latest coordinates.
7. Leaflet displays the received location on an OpenStreetMap.

## Important Limitations

- This is a beginner-level prototype.
- The application stores only the latest location in memory.
- It currently supports one shared location at a time.
- Location data is lost when the Flask server restarts.
- Separate user accounts and sharing sessions are not implemented.
- The current password authentication is basic and should be improved before production use.

## Privacy and Safety

Location sharing must always be voluntary. Users must explicitly grant browser location permission and choose to start sharing. They can stop sharing at any time.

Do not share passwords, private tunnel links or real GPS coordinates publicly.

## Author

Sam Augustine Solomon

**Project:** Explore Together – Live GPS Location Sharing System
