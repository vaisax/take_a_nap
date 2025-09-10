# Nap Time Mouse Mover

A lightweight Python Flask application that keeps your computer awake by subtly moving your mouse cursor in a circular pattern. Perfect for those moments when you want to take a nap without your screen locking! 😴

The app features a starry, interactive web interface where you place your mouse cursor in a circle to activate the mouse mover. Once activated, it stays on with a "Sweet dreams! 😴" message, moving the cursor every 60 seconds to prevent sleep mode.

Built by Vaibhav Saxena, who is probably napping right now! 💤

## Features
- **Web Interface**: A beautiful, starry UI with a glowing circle to start the mouse mover.
- **Automatic Mouse Movement**: Moves the mouse in a 5cm (~150px) radius circle around the initial position.
- **Permanent Activation**: Once the cursor enters the circle, the mover stays active with a green glow and "Sweet dreams! 😴" message, even if the cursor leaves.
- **Local Server**: Runs on `localhost:5000` (or `5001` if port conflict) using Flask.
- **Error Handling**: Displays connection errors if the server isn't running.

## Prerequisites
- **Python 3.8+**: Ensure Python is installed ([python.org](https://www.python.org)).
- **Git**: For cloning the repository ([git-scm.com](https://git-scm.com)).
- A desktop environment (Windows, macOS, or Linux with a display server like X11) for `pyautogui` to work.

## Setup Instructions
1. **Clone the Repository**:
   ```bash
   git clone https://github.com/vaisax/take_a_nap.git
   cd take_a_nap
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   This installs `Flask`, `Flask-CORS`, `PyAutoGUI`, and their dependencies.

3. **Run the Application**:
   ```bash
   python app.py
   ```
   - The server starts on `http://localhost:5000` (or `5001` if `5000` is in use).
   - Check the terminal for the exact URL (e.g., `Server running on http://localhost:5000`).

4. **Access the App**:
   - Open a web browser and go to `http://localhost:5000` (or `http://localhost:5001`).
   - If you see "Server not connected," ensure the server is running and the port matches.

## Usage
1. Open `http://localhost:5000` in your browser.
2. Move your mouse cursor into the glowing circle in the center of the screen.
3. After 3 seconds, the circle turns green, and the message changes to "Sweet dreams! 😴".
4. The mouse mover activates, moving the cursor subtly every 60 seconds to keep your computer awake.
5. The mover stays active indefinitely (even if you move the cursor out of the circle) until you stop the server (`Ctrl+C` in the terminal).
6. Check the terminal for logs of mouse movements (e.g., `Moved mouse to (x, y)`).

## Project Structure
```
take_a_nap/
├── app.py              # Flask server with mouse mover logic
├── templates/
│   └── index.html      # Web interface with starry UI
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

## Requirements
Listed in `requirements.txt`:
- Flask==3.0.3
- Flask-CORS==4.0.1
- PyAutoGUI==0.9.54
- Additional dependencies (e.g., Pillow for PyAutoGUI)

Install with:
```bash
pip install -r requirements.txt
```

## Troubleshooting
- **"Server not connected" in UI**:
  - Ensure `app.py` is running (`python app.py`).
  - Check the browser console (F12 > Console) for errors.
  - Verify the port: If `5000` is in use, the server falls back to `5001`. Update `SERVER_URL` in `index.html` to `http://localhost:5001` if needed.
  - Test server: Visit `http://localhost:5000/test` to see `{"message": "Server is working! 🎉", ...}`.
- **PyAutoGUI errors**:
  - Ensure you're running on a desktop with a display (not headless/SSH).
  - On Linux, install X11 dependencies (e.g., `sudo apt-get install python3-xlib`).
  - On macOS, grant accessibility permissions to Python in System Settings.
- **Port conflicts**:
  - Check if `5000` is in use: `lsof -i :5000` (Linux/macOS) or `netstat -aon | findstr :5000` (Windows).
  - The server auto-tries `5001` if needed.

## Limitations
- **Local Only**: This app uses `pyautogui` to control the local mouse, so it must run on the user's machine (not a cloud server).
- **Platform**: Works on Windows, macOS, Linux (with display server). Headless environments (e.g., WSL without GUI, cloud servers) are not supported.
- **Security**: `pyautogui.FAILSAFE` is disabled to allow uninterrupted movement. Be cautious when running.

## Contributing
Feel free to fork, submit issues, or create pull requests on [GitHub](https://github.com/vaisax/take_a_nap). Ideas for improvements:
- Add a toggle to stop the mouse mover via the UI.
- Support customizable movement intervals/radius.
- Enhance the starry UI with more animations.

## License
dont care, go chicken bananas!

## Credits
Built by Vaibhav Saxena, inspired by the need for productive napping! 😴

---

Happy napping! 💤 If you enjoy this project, give it a ⭐ on GitHub!