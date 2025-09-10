from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import pyautogui
import threading
import time
import math
import random
from datetime import datetime
import json
import logging

app = Flask(__name__)
CORS(app)  # Enable CORS for cross-origin requests

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Global state
mouse_mover_active = False
mouse_mover_thread = None
current_position = {'x': 0, 'y': 0}
circle_center = {'x': 0, 'y': 0}
circle_radius = 150  # 5cm ≈ 150px

# Disable pyautogui failsafe
pyautogui.FAILSAFE = False

def move_mouse_in_circle():
    global mouse_mover_active, current_position, circle_center, circle_radius
    
    logger.info("Mouse mover activated! Waiting 3 seconds before first movement...")
    logger.info(f"Circle center: ({circle_center['x']}, {circle_center['y']}), radius: {circle_radius}")
    
    # Double-check the center position is valid
    if circle_center['x'] == 0 and circle_center['y'] == 0:
        logger.warning("Circle center is (0,0)! Getting fresh mouse position...")
        try:
            fresh_x, fresh_y = pyautogui.position()
            if fresh_x != 0 or fresh_y != 0:
                circle_center['x'] = fresh_x
                circle_center['y'] = fresh_y
                logger.info(f"Updated circle center to: ({fresh_x}, {fresh_y})")
            else:
                # Use screen center as last resort
                screen_width, screen_height = pyautogui.size()
                circle_center['x'] = screen_width // 2
                circle_center['y'] = screen_height // 2
                logger.info(f"Using screen center: ({circle_center['x']}, {circle_center['y']})")
        except Exception as e:
            logger.error(f"Error getting fresh position: {e}")
    
    for _ in range(30):  # 3 seconds
        if not mouse_mover_active:
            logger.info("Mouse mover stopped during initial delay")
            return
        time.sleep(0.1)
    
    while mouse_mover_active:
        try:
            # Generate random angle and distance within circle
            angle = random.uniform(0, 2 * math.pi)
            distance = random.uniform(10, circle_radius - 40)  # Stay well within bounds
            
            # Calculate new position relative to circle center
            new_x = int(circle_center['x'] + math.cos(angle) * distance)
            new_y = int(circle_center['y'] + math.sin(angle) * distance)
            
            # Double-check we're within bounds
            actual_distance = math.sqrt((new_x - circle_center['x'])**2 + (new_y - circle_center['y'])**2)
            if actual_distance > circle_radius - 40:
                logger.warning(f"Position ({new_x}, {new_y}) too far from center, skipping")
                continue
            
            # Make sure coordinates are positive and reasonable
            if new_x < 0 or new_y < 0:
                logger.warning(f"Negative coordinates ({new_x}, {new_y}), skipping")
                continue
            
            # Move cursor smoothly
            pyautogui.moveTo(new_x, new_y, duration=0.5)
            
            # Update current position
            current_position = {'x': new_x, 'y': new_y}
            
            timestamp = datetime.now().strftime("%H:%M:%S")
            distance_from_center = math.sqrt((new_x - circle_center['x'])**2 + (new_y - circle_center['y'])**2)
            logger.info(f"[{timestamp}] Moved mouse to ({new_x}, {new_y}) - Distance from center: {distance_from_center:.1f}px")
            
            # Wait 60 seconds before next movement
            for _ in range(600):  # Check every 0.1 seconds for 60 seconds
                if not mouse_mover_active:
                    logger.info("Mouse mover stopped")
                    return
                time.sleep(0.1)
                
        except Exception as e:
            logger.error(f"Error moving mouse: {e}")
            break

@app.route('/test', methods=['GET'])
def test_connection():
    return jsonify({'message': 'Server is working! 🎉', 'timestamp': datetime.now().isoformat()})

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start_mouse_mover', methods=['POST'])
def start_mouse_mover():
    global mouse_mover_active, mouse_mover_thread, circle_center
    
    data = request.get_json() or {}
    circle_center['x'] = data.get('centerX', 0)
    circle_center['y'] = data.get('centerY', 0)
    
    if not mouse_mover_active:
        mouse_mover_active = True
        mouse_mover_thread = threading.Thread(target=move_mouse_in_circle)
        mouse_mover_thread.daemon = True
        mouse_mover_thread.start()
        logger.info("Mouse mover started")
        return jsonify({'status': 'started', 'message': 'Mouse mover activated'})
    
    logger.warning("Mouse mover already active")
    return jsonify({'status': 'already_running', 'message': 'Mouse mover already active'})

@app.route('/stop_mouse_mover', methods=['POST'])
def stop_mouse_mover():
    global mouse_mover_active
    
    mouse_mover_active = False
    logger.info("Mouse mover stopped")
    return jsonify({'status': 'stopped', 'message': 'Mouse mover deactivated'})

@app.route('/status', methods=['GET'])
def get_status():
    return jsonify({
        'active': mouse_mover_active,
        'position': current_position,
        'center': circle_center
    })

if __name__ == '__main__':
    logger.info("🌟 Nap Time Mouse Mover Server Starting...")
    logger.info("📍 Built by Vaibhav Saxena who is prolly napping rn!")
    
    # Try port 5000, fall back to 5001 if port is in use
    port = 5000
    try:
        app.run(debug=True, host='0.0.0.0', port=port)
    except OSError as e:
        logger.warning(f"Port {port} in use, trying port 5001: {e}")
        port = 5001
        app.run(debug=True, host='0.0.0.0', port=port)
    logger.info(f"🚀 Server running on http://localhost:{port}")
    logger.info("💤 Ready for some productive napping!")