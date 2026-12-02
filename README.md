# Maya – Gesture-Controlled Virtual Mouse and Voice Assistant

Maya is a Windows-based virtual mouse and voice assistant that enables hands-free computer interaction using hand gestures and voice commands. It combines computer vision, hand tracking, speech recognition, and text-to-speech technologies to control mouse operations and perform common desktop tasks.

The project uses **MediaPipe** and **OpenCV** for real-time hand tracking, **PyAutoGUI** for mouse and keyboard operations, and **SpeechRecognition** with **pyttsx3** for voice interaction.

## Features

### 1. Gesture-Controlled Virtual Mouse

Maya uses a webcam to detect and recognize hand gestures in real time.

| Hand Gesture | Function |
|---|---|
| V Gesture (Index + Middle fingers) | Move mouse cursor |
| Fist | Drag and drop |
| Middle finger gesture | Left click |
| Index finger gesture | Right click |
| Two fingers closed | Double click |
| Minor hand pinch movement | Horizontal and vertical scrolling |
| Major hand pinch movement | Volume and brightness control |

### 2. Voice Assistant – Maya

Maya supports voice commands through microphone input. Say **"Maya"** before giving a command.

**Available voice commands:**

| Voice Command | Function |
|---|---|
| Maya, hello | Greets the user |
| Maya, what is your name | Introduces Maya |
| Maya, date | Announces the current date |
| Maya, time | Announces the current time |
| Maya, thank you | Responds to the user |
| Maya, search Python programming | Searches Google |
| Maya, open calculator | Opens Calculator |
| Maya, open notepad | Opens Notepad |
| Maya, open paint | Opens Paint |
| Maya, open command prompt | Opens Command Prompt |
| Maya, open file explorer | Opens File Explorer |
| Maya, open control panel | Opens Control Panel |
| Maya, open YouTube | Opens the corresponding website |
| Maya, close notepad | Closes Notepad |
| Maya, close tab | Closes the current browser tab |
| Maya, close maps | Closes the Google Maps tab |
| Maya, close YouTube | Attempts to close the matching browser tab |
| Maya, copy | Copies selected content |
| Maya, paste | Pastes copied content |
| Maya, where is Hyderabad | Searches for a location in Google Maps |
| Maya, locate Mumbai | Searches for a location in Google Maps |
| Maya, exit | Terminates Maya |

**Note:** Unknown application names are treated as website names. Website opening uses a constructed `.com` address.

## Technologies Used

- Python
- OpenCV
- MediaPipe
- SpeechRecognition
- pyttsx3
- PyAutoGUI
- PyGetWindow
- Pynput
- PyCaw
- Screen Brightness Control
- Webbrowser
- Google Speech Recognition

## Project Structure

```text
Voice Assistant & Gesture-Controlled Virtual Mouse/
│
├── src/
│   ├── UMaya.py
│   ├── Gesture_Controller.py
│   ├── Gesture_Controller_Gloved.py
│   ├── Proton.py
│   ├── app.py
│   ├── LOGO.png
│   │
│   ├── web/
│   └── calib_images/
│
│
└── requirements.txt
```

**Main files:**

- `UMaya.py` – Main Maya voice assistant integrating voice commands and gesture recognition.
- `Gesture_Controller.py` – Performs hand detection, gesture recognition, and mouse control.
- `Gesture_Controller_Gloved.py` – Alternative gesture controller using the glove-based implementation.
- `requirements.txt` – Lists the project's Python dependencies.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

Navigate to the project directory:

```bash
cd Voice Assistant & Gesture-Controlled Virtual Mouse
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Install additional packages imported by the current Maya implementation:

```bash
pip install PyAudio PyGetWindow psutil
```

**Note:** PyAudio installation may require a compatible Windows wheel or other installation steps depending on your Python version.

### 4. Hardware Requirements

- Windows computer
- Working webcam
- Microphone
- Speakers or headphones
- Internet connection for Google speech recognition and online searches

### 5. Run Maya

Navigate to the `src` directory:

```bash
cd src
```

Start the assistant:

```bash
python UMaya.py
```

Maya will:
1. Initialize the voice assistant.
2. Start the gesture controller in a separate thread.
3. Display the webcam feed.
4. Recognize hand gestures.
5. Listen for voice commands containing the wake word "Maya".

## How It Works

### Gesture Recognition Workflow

1. The webcam captures live video.
2. OpenCV processes the video frames.
3. MediaPipe detects hand landmarks.
4. The gesture recognition module identifies hand gestures.
5. The controller maps recognized gestures to mouse operations.
6. PyAutoGUI executes the corresponding actions.

### Voice Assistant Workflow

1. The microphone captures the user's voice.
2. SpeechRecognition processes the audio using Google's speech recognition service.
3. Maya checks whether the recognized command contains the wake word "Maya".
4. The command handler identifies the requested operation.
5. Maya executes the corresponding action.
6. pyttsx3 provides spoken responses.

## Important Notes

- This project is designed for Windows.
- A working webcam and microphone are required.
- Google speech recognition requires an internet connection.
- The default microphone is selected unless configured otherwise.
- The current voice assistant uses the Windows SAPI5 speech engine.
- The Edge browser executable path is hardcoded in the current implementation and may need adjustment on different systems.
- Pressing the Enter key in the gesture controller webcam window stops gesture recognition.
- Voice commands are processed when the recognized speech contains the word "Maya".

## Future Enhancements

- Add support for more desktop applications.
- Improve voice recognition accuracy.
- Add customizable wake-word detection.
- Improve gesture recognition and responsiveness.
- Add a graphical user interface for Maya.
- Implement offline speech recognition.
- Improve application and browser tab management.
- Add multilingual voice command support.

## Conclusion

Maya provides a hands-free computer interaction system by combining voice commands and hand gestures. It enables users to control mouse movements, perform clicking and scrolling operations, manage system volume and brightness, open applications, search the web, and locate places using voice commands.

The project demonstrates the practical integration of computer vision, speech recognition, and automation using Python.

---

**Project:** Maya – Gesture-Controlled Virtual Mouse and Voice Assistant  
**Platform:** Windows  
**Programming Language:** Python
