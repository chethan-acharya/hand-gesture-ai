# hand-gesture-ai
An AI-based hand gesture recognition project built using Python.
# 🟢 Matrix Camera ASCII Art

A real-time webcam-to-ASCII art application built with Python and OpenCV. Transform your live camera feed into green-colored ASCII characters directly inside your terminal, inspired by the iconic digital world of **The Matrix**.

![Matrix Theme](https://img.shields.io/badge/Theme-Matrix%20Green-00ff00?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green?style=for-the-badge&logo=opencv)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

## ✨ Features

- 📷 **Real-Time Webcam:** Converts live camera input into ASCII art.
- 🟢 **Matrix Green Theme:** Uses 8 different shades of green with ANSI 256-color support.
- 🔤 **5 Symbol Sets:** Switch between different ASCII art styles.
- 🔄 **Color Inversion:** Reverse brightness mapping instantly.
- 📏 **Adjustable Width:** Resize ASCII output dynamically.
- ⚡ **FPS Counter:** Displays real-time average frame rate.
- 🖥️ **Terminal Interface:** Runs directly inside your command-line terminal.
- 🔁 **Mirror Effect:** Flips the webcam feed horizontally for a natural selfie experience.

## 🎨 Symbol Sets

| Key | Mode | Description |
|---|---|---|
| 1 | Classic +/- | Traditional ASCII characters |
| 2 | Matrix Style | Extended ASCII character collection |
| 3 | Blocks | Block-based characters |
| 4 | Math & Shapes | Mathematical and geometric symbols |
| 5 | Braille Dots | Braille-based visual patterns |

## 🛠️ Requirements

- Python 3.x
- Webcam or USB camera
- Terminal with ANSI 256-color support
- OpenCV
- NumPy

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/matrix-camera-ascii.git
```

### 2. Navigate to the project directory

```bash
cd matrix-camera-ascii
```

### 3. Install dependencies

```bash
python -m pip install opencv-python numpy
```

### 4. Run the application

```bash
python camera_ascii.py
```

## 🎮 Keyboard Controls

| Key | Function |
|---|---|
| `Q` | Quit application |
| `+` or `=` | Increase ASCII width |
| `-` or `_` | Decrease ASCII width |
| `I` | Invert brightness |
| `1` | Classic symbol set |
| `2` | Matrix symbol set |
| `3` | Block symbol set |
| `4` | Math & Shapes symbol set |
| `5` | Braille symbol set |

## 📂 Project Structure

```text
matrix-camera-ascii/
│
├── camera_ascii.py     # Main Python application
├── README.md           # Project documentation
└── requirements.txt    # Python dependencies
```

### requirements.txt

```text
opencv-python
numpy
```

## ⚙️ How It Works

The application follows a simple image-processing pipeline:

1. Captures live video from the webcam using OpenCV.
2. Converts each video frame into grayscale.
3. Resizes the frame according to the selected terminal width.
4. Maps pixel brightness values to ASCII characters.
5. Assigns one of eight green ANSI colors to each pixel.
6. Renders the resulting ASCII frame directly in the terminal.
7. Updates continuously to create a real-time camera effect.

## 💻 Compatibility

| Platform | Support |
|---|---|
| Windows | Supported |
| Linux | Supported |
| macOS | Supported |

**Note:** Use a terminal that supports ANSI escape sequences and 256 colors. Camera permissions may be required.

## 🐛 Troubleshooting

**OpenCV installation error**

```bash
python -m pip install opencv-python
```

**NumPy installation error**

```bash
python -m pip install numpy
```

**Could not open camera**

- Check whether your webcam is connected.
- Allow camera permissions.
- Close other applications using the webcam.
- Try changing `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)` if you have multiple cameras.

**Colors not displaying correctly**

Use a modern terminal with ANSI 256-color support.

## 🚀 Future Improvements

- [ ] Matrix falling-character animation.
- [ ] Brightness and contrast adjustment.
- [ ] Adjustable camera resolution.
- [ ] Screenshot export.
- [ ] Multiple camera support.
- [ ] Custom ASCII character sets.
- [ ] FPS optimization.
- [ ] Full-screen terminal mode.

## 🤝 Contributing

Contributions are welcome!

1. Fork this repository.
2. Create a new branch.
3. Make your changes.
4. Submit a pull request.

## 📜 License

This project is licensed under the MIT License.

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!

**Welcome to the Matrix. Follow the green pixels.** 🟢

---

Made with ❤️ using Python and OpenCV.
