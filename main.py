import speech_recognition as sr
import pyttsx3
import datetime
from tkinter import *
import re
import math
from factorial import fact
from basic_calculation import add, sub, multiply, divide
from functions_for_power_calculation import find_sqrt, cube_root, power, square, cube
import threading
import sys
from word2number import w2n                                                                                        


print("Your Speech Recognition version is: " + sr.__version__)
engine = pyttsx3.init()
voice = engine.getProperty('voices')
engine.setProperty('voice', voice[len(voice) - 1].id)
rate = engine.getProperty('rate')
engine.setProperty('rate', rate - 62)

def response(audio):
    print(f"Calc: {audio}")
    engine.say(audio)
    engine.runAndWait()

def my_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        print("Listening....")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio, language="en-in")
        print(f"User: {command}")
    except sr.UnknownValueError:
        response("Sorry! I did not get that. Could you please try again?")
        return None   
    return command


def handle_calculation(command):
    command = command.lower()
    result = ""
    numbers = list(map(str, re.findall(r"[-+]?\d*\.?\d+", command.replace(',', ''))))
    words_to_numbers = re.findall(r'\b(two|three|four|five|six|seven|eight|nine|one|zero|ten|thousand|hundred|lakh|million|billion)\b', command)
    if words_to_numbers:
        try:
            numbers += [str(w2n.word_to_num(word)) for word in words_to_numbers]
        except ValueError:
            pass

    # Handle basic operations
    if "+" in command or "sum" in command or "add" in command:
        result = add(numbers)
    elif "-" in command or "minus" in command or "subtract" in command:
        result = sub(numbers)
    elif "*" in command or 'multiply' in command or "product" in command:
        result = multiply(numbers)
    elif "divide by" in command or "division" in command or "/" in command:
        result = divide(numbers)
    
    # Handle Square (x^2)
    elif "square of" in command:
        if numbers:
            result = square(numbers)
        else:
            result = "Please provide a number to square."

    # Handle Square Root (√ or sqrt)
    elif "square root" in command or "√" in command:
        if numbers:
            result = find_sqrt(numbers)
        else:
            result = "Please provide a number for square root."

    # Handle Cube (x^3)
    elif "cube of" in command:
        if numbers:
            result = cube(numbers)
        else:
            result = "Please provide a number to cube."

    # Handle Cube Root
    elif "cube root" in command:
        if numbers:
            result = cube_root(numbers)
        else:
            result = "Please provide a number for cube root."

    # Handle Power (x^y or to the power of)
    elif "^" in command or "to the power" in command or "raised to the power" in command or "power of" in command:
        if len(numbers) >= 2:
            result = power(numbers)
        else:
            result = "Please provide both the base and exponent for the power operation."

    # Handle Factorial
    elif "factorial" in command:
        if numbers:
            result = fact(numbers)
        else:
            result = "Please provide a number for factorial."

    # Handle Logarithms
    elif "log" in command:
        if numbers:
            try:
                num = float(numbers[0])
                if num > 0:
                    result = float(format(math.log10(num), '.10f'))
                else:
                    result = "Cannot compute log of a non-positive number."
            except ValueError:
                result = "Invalid input for log calculation."
        else:
            result = "Please provide a number for the logarithm."

    # Handle Exponential (ln)
    elif "ln of" in command :
        if numbers:
            try:
                num = float(numbers[0])
                if num > 0:
                    result = float(format(math.log(num), '.10f'))
                else:
                    result = "Cannot compute ln of a non-positive number."
            except ValueError:
                result = "Invalid input for ln calculation."

    # Handle Modulo Operation
    elif "mod" in command:
        if len(numbers) == 2:
            result = float(numbers[0]) % float(numbers[1])
    
    # Handle trigonometric functions (example for sine, cosine, etc.)
    elif "cosine" in command or "cos" in command and "hyperbolic" not in command:
        if numbers:
            try:
                angle_in_degrees = float(numbers[0])
                angle_in_radians = math.radians(angle_in_degrees)
                #result = math.cos(angle_in_radians)
                result = round(math.cos(angle_in_radians), 4)
            except ValueError:
                result = "Invalid input for cosine calculation."
        else:
            result = "Please provide an angle for the cosine operation."
    elif "sine" in command and "hyperbolic" not in command:
        if numbers:
            try:
                angle_in_degrees = float(numbers[0])
                angle_in_radians = math.radians(angle_in_degrees)
                #result = math.sin(angle_in_radians)
                result = round(math.sin(angle_in_radians), 4)
            except ValueError:
                result = "Invalid input for sine calculation."
        else:
            result = "Please provide an angle for the sine operation."
    
    
    elif "tangent" in command or "tan" in command and "hyperbolic" not in command:
        if numbers:
            try:
                angle_in_degrees = float(numbers[0])
                angle_in_radians = math.radians(angle_in_degrees)
                #result = math.tan(angle_in_radians)
                result = round(math.tan(angle_in_radians), 4)
            except ValueError:
                result = "Invalid input for tangent calculation."
        else:
            result = "Please provide an angle for the tangent operation."
    
    elif "hyperbolic cosine of" in command:
        if numbers:
            try:
                num = float(numbers[0])
                result = math.cosh(num)
                result = round(result, 4)
            except ValueError:
                result = "Invalid input for hyperbolic cosine calculation."
        else:
            result = "Please provide a number for the hyperbolic cosine operation."
    elif "hyperbolic sine of" in command:
        if numbers:
            try:
                num = float(numbers[0])
                result = math.sinh(num)
                result = round(result, 4)
            except ValueError:
                result = "Invalid input for hyperbolic sine calculation."
        else:
            result = "Please provide a number for the hyperbolic sine operation."
    
    elif "hyperbolic tangent of" in command:
        if numbers:
            try:
                num = float(numbers[0])
                result = math.tanh(num)
                result = round(result, 4)
            except ValueError:
                result = "Invalid input for hyperbolic tangent calculation."
        else:
            result = "Please provide a number for the hyperbolic tangent operation."

    elif "exit" in command:
        response("Exiting the program. Goodbye!")
        root.quit()  # Close the tkinter window
        sys.exit()  # Exit the program
        
    if result == "":
        result = "Sorry, I could not process that request."

    return result

def click(button):
    if button == "C":
        entryField.delete(0, END)
        return

    if button == "=":
        user_input = entryField.get().lower()
        try:
            if "cos" in user_input or "sin" in user_input or "tan" in user_input:
                if "cosh" not in user_input and "sinh" not in user_input and "tanh" not in user_input:
                    result = handle_trig_functions(user_input)  
                else:
                    result = handle_hyperbolic_functions(user_input)  
            elif "log" in user_input:
                result = handle_logarithm(user_input)  
            elif "ln" in user_input:
                result = handle_ln(user_input)  
            elif "power" in user_input or "^" in user_input:
                result = handle_power(user_input)  
            elif "cosh" in user_input or "sinh" in user_input or "tanh" in user_input:
                result = handle_hyperbolic_functions(user_input)  
            elif "sq" in user_input:
                result = handle_square(user_input)  
            elif "cube" in user_input:
                result = handle_cube(user_input)  
            elif "square root" in user_input or "√" in user_input:
                result = handle_square_root(user_input)  
            elif "cube root" in user_input or chr(8731) in user_input:
                result = handle_cube_root(user_input)  
            elif "!" in user_input:
                result = handle_factorial(user_input)  
            else:
                result = eval(user_input)  
            entryField.delete(0, END)
            entryField.insert(0, result)
        except Exception as e:
            entryField.delete(0, END)
            entryField.insert(0, "Error")
        return

    entryField.insert(END, button)


def handle_trig_functions(expression):
    try:
        if "cos" in expression:
            angle = float(expression.split("cos")[1].strip())  
            result = math.cos(math.radians(angle))  
        elif "sin" in expression:
            angle = float(expression.split("sin")[1].strip())  
            result = math.sin(math.radians(angle))  
        elif "tan" in expression:
            angle = float(expression.split("tan")[1].strip())  
            result = math.tan(math.radians(angle))  
        else:
            result = "Unknown trigonometric function"
        return result
    except Exception as e:
        return "Error in trigonometric calculation"


def handle_hyperbolic_functions(expression):
    try:
        if "cosh" in expression:
            number = float(expression.split("cosh")[1].strip())  
            result = math.cosh(number) 
        elif "sinh" in expression:
            number = float(expression.split("sinh")[1].strip())  
            result = math.sinh(number)  
        elif "tanh" in expression:
            number = float(expression.split("tanh")[1].strip())  
            result = math.tanh(number)  
        else:
            result = "Unknown hyperbolic function"
        return result
    except Exception as e:
        return "Error in hyperbolic function calculation"


def handle_logarithm(expression):
    try:
        number = float(expression.split("log")[1].strip())
        if number > 0:
            result = math.log10(number)
        else:
            result = "Logarithm of a non-positive number is undefined"
        return result
    except Exception as e:
        return "Error in logarithm calculation"


def handle_ln(expression):
    try:
        number = float(expression.split("ln")[1].strip())  
        if number > 0:
            result = math.log(number)  
        else:
            result = "Ln of a non-positive number is undefined"
        return result
    except Exception as e:
        return "Error in natural logarithm calculation"


def handle_power(expression):
    try:
        base, exponent = expression.split("^")  
        base = float(base.strip())
        exponent = float(exponent.strip())
        result = math.pow(base, exponent)  
        return result
    except Exception as e:
        return "Error in power calculation"


def handle_square(expression):
    try:
        number = float(expression.split("sq")[1].strip())  
        result = number ** 2  
        return result
    except Exception as e:
        return "Error in square calculation"


def handle_cube(expression):
    try:
        number = float(expression.split("cube")[1].strip())  
        result = number ** 3  
        return result
    except Exception as e:
        return "Error in cube calculation"


def handle_square_root(expression):
    try:
        if "√" in expression:
            number = float(expression.split("√")[1].strip())  
        else:
            number = float(expression.split("square root")[1].strip())  
        if number >= 0:
            result = math.sqrt(number)  
        else:
            result = "Square root of a negative number is undefined"
        return result
    except Exception as e:
        return "Error in square root calculation"


def handle_cube_root(expression):
    try:
        if chr(8731) in expression:
            number = float(expressio.split(chr(8731))[1].strip())
        else:
            number = float(expression.split("cube root")[1].strip())
        result = number ** (1 / 3)
        return result
    except Exception as e:
        return "Error in cube root calculation"


def handle_factorial(expression):
    try:
        number = int(expression.split("!")[0].strip())
        if number >= 0:
            result = math.factorial(number)
        else:
            result = "Factorial is only defined for non-negative integers"
        return result
    except Exception as e:
        return "Error in factorial calculation"


def update_gui_with_result(result):
    entryField.delete(0, END)
    entryField.insert(0, result)
                
import time

button_clicked = False  
last_click_time = None  
gap_threshold = 10  

# Audio processing thread
def audio_thread():
    calculator_active = False  
    last_listen_time = time.time() 
    
    while True:
        current_time = time.time()

        if button_clicked and (current_time - last_click_time) < gap_threshold:
            time.sleep(gap_threshold - (current_time - last_click_time))
        
        if current_time - last_listen_time >= gap_threshold:
            command = my_command()  
            if command:
                if "start" in command.lower():  
                    calculator_active = True
                    response("Calculator is now activated. You can start giving commands.")
                    last_listen_time = current_time  
                elif calculator_active:
                    update_gui_with_result(command)
                    result = handle_calculation(command)
                    response(f"{command} is: {result}")
                    update_gui_with_result(result)
                else:
                    continue  
            else:
                continue  
        
        elif gui_button_clicked():  
            response("Listening stopped.")
            break  
def gui_button_clicked():
    global button_clicked, last_click_time

    if button_clicked:
        last_click_time = time.time()  
        button_clicked = False  
        return True
    else:
        return False


def on_button_click():
    global button_clicked
    button_clicked = True  

root = Tk()
root.geometry('1080x720+100+100')
root.title("Smart Calculator")                                    
root.configure(background="white")
root.resizable(width= True, height= True)

entryField = Entry(root, font=("arial", "20", "bold"), bg="white", fg='black', bd=10, relief=SUNKEN, width=86, justify=RIGHT)
entryField.grid(row=0, column=0, columnspan=8)

for i in range(8): 
    root.grid_columnconfigure(i, weight=1, uniform="equal")
for i in range(7): 
    root.grid_rowconfigure(i, weight=1, uniform="equal")
                   
button_list = ["C", "CE", "√", "+", "π", "cos", "tan", "sin",
               "1", "2", "3", "-", "2π", "cosh", "tanh", "sinh",
               "4", "5", "6", "*", chr(8731), "^", "sq", "cube",
               "7", "8", "9", "/", "ln", "deg", "rad", "e",
               "0", ".", "%", "=", "log", "(", ")", "!"]

temp = 1
rowvalue = 1
columnvalue = 0

for i in button_list:
    btn = Button(root, width=5, height=2, bg='white', font=("arial", "18", "bold"), bd=2, fg='black'
                 , relief=SUNKEN, text=i, command=lambda button=i: click(button))
    btn.grid(row=rowvalue, column=columnvalue, sticky="news")
    columnvalue += 1
    if columnvalue > 7:
        rowvalue += 1
        columnvalue = 0

root.bind('<Return>', lambda event: click('=')) 
root.bind('<BackSpace>', lambda event: click('C')) 
root.bind('<Key>', lambda event: handle_key(event.char) if event.char else None)  

def handle_key(key):
    try:
        if key in ['+', '-', '*', '/', '^', '.', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']:
            click(key)
        elif key == 'c':  
            click('cos')  
        elif key == 's':  
            click('sin')  
        elif key == 't':  
            click('tan')  
        elif key == 'ch':
            click('cosh')
        elif key == 'sh':
            click('sinh')
        elif key == 'th':
            click('tanh')
        elif key == 'l':
            click('log')
        elif key == '=':
            click('=')
        else:
            click(key)
    except Exception as e:
        print(f"Error handling key '{key}': {e}")

audio_threading = threading.Thread(target=audio_thread)
audio_threading.daemon = True
audio_threading.start()

root.mainloop()
