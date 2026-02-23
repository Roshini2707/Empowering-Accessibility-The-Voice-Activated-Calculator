# Empowering Accessibility: The Voice-Activated Calculator

This project is a Python-based smart calculator designed to enhance accessibility by allowing users to perform mathematical operations through voice commands or a graphical user interface (GUI). It leverages speech recognition and text-to-speech technologies to provide a hands-free calculation experience.

## Features

* **Voice Recognition**: Uses Google Speech Recognition to interpret spoken mathematical commands.
* **Text-to-Speech**: Provides audio responses for results and system status using `pyttsx3`.
* **Comprehensive Operations**:
* **Basic Arithmetic**: Addition, subtraction, multiplication, and division.
* **Advanced Math**: Square, cube, square root, cube root, and power (x^y).
* **Scientific Functions**: Factorials, logarithms (log10), and natural logarithms (ln).
* **Trigonometry**: Sine, cosine, and tangent (both standard and hyperbolic).


* **Dynamic GUI**: A fully functional Tkinter-based interface for users who prefer manual input.
* **Natural Language Support**: Capable of converting word-based numbers (e.g., "five") into numerical values for calculations.

## File Structure

* `main.py`: The core script that integrates the GUI, speech recognition thread, and command handling logic.
* `basic_calculation.py`: Contains functions for addition, subtraction, multiplication, and division.
* `functions_for_power_calculation.py`: Modules for square, cube, square root, cube root, and power operations.
* `factorial.py`: Implements a dynamic programming approach to calculate factorials.

## Installation

### Prerequisites

Ensure you have Python installed along with the following libraries:

* `SpeechRecognition`
* `pyttsx3`
* `word2number`
* `tkinter` (usually included with Python)

### Setup

1. Clone the repository.
2. Install dependencies:
```bash
pip install SpeechRecognition pyttsx3 word2number

```



## Usage

1. Run the application:
```bash
python main.py

```


2. **Voice Activation**: Say "start" to activate the voice listener.
3. **Perform Calculations**:
* Speak commands like "What is the square root of 64?" or "Add five and ten".
* Alternatively, use the GUI buttons to input expressions and press `=`.


4. **Exit**: Say "exit" or close the window to terminate the program.

## Technical Details

* **Multi-threading**: The application runs the audio processing on a background thread to ensure the GUI remains responsive.
* **Regular Expressions**: Uses `re` to parse numerical values and operators from spoken strings.
* **Error Handling**: Includes robust error catching for invalid inputs or unrecognized speech to ensure a smooth user experience.
