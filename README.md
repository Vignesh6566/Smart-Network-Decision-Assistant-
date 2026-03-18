# Smart Network Decision Assistant

An intelligent, rule-based web application that analyzes network conditions (bandwidth, latency, device load) and provides optimization recommendations tailored to your usage type.

## Features
- **Intelligent Analysis**: Rule-based Engine that evaluates network health.
- **Usage-Specific Logic**: Custom insights for Gaming, Streaming, Video Calls, and Browsing.
- **Premium UI**: Modern dark-mode interface with glassmorphism and real-time feedback.
- **Lightweight**: Built with Flask and standard web technologies.

## Technology Stack
- **Backend**: Python (Flask)
- **Frontend**: HTML5, Modern CSS (Glassmorphism), Vanilla JavaScript (Fetch API)
- **Logic**: Custom rule-based inference engine (`src/logic.py`)

## Input Parameters
- **Bandwidth (Mbps)**: Your current internet download speed.
- **Latency (ms)**: Also known as 'ping', measuring the response time of your connection.
- **Connected Devices**: The number of devices currently sharing the network.
- **Usage Type**: The primary activity you want to optimize (e.g., Gaming, Streaming).

## Example Output
- **Network Status**: Moderate
- **Recommendations**:
    - Reduce the number of connected devices to free up bandwidth.
    - Gaming requires low latency; consider a wired connection.
    - 4K streaming may buffer at current speeds.

## How to Run
1. **Prerequisites**: Ensure you have Python 3.8+ installed.
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Launch the App**:
   ```bash
   python app.py
   ```
4. **Access**: Open your browser and navigate to `http://127.0.0.1:5000`
