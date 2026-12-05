# Simple Calculator

A basic desktop calculator built with Python and Tkinter. It has a small window with number buttons and the four basic arithmetic operations.

## Features

- Addition, subtraction, multiplication and division
- Buttons for digits 0–9
- A Clear button to reset the input
- A simple graphical interface built with `tkinter` and `ttk`

## Requirements

- Python 3.x
- Tkinter, which comes with most Python installations and needs no extra install

On some Linux systems you may need to install it separately:

```bash
sudo apt install python3-tk
```

## How to Run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python Calculaor.py
```

## How to Use

1. Click the number buttons to type the first number.
2. Click an operator (`+`, `-`, `*`, `/`).
3. Type the second number.
4. Click `=` to see the result.
5. Click `Clear` to empty the display and start over.

**Example:** `12` → `+` → `8` → `=` shows `20`.

## Project Structure

```
Calculator/
├── Calculaor.py   # Main application file
└── README.md      # Project documentation
```

## How It Works

- `click(num)` appends the pressed digit to the display.
- `add()`, `subtract()`, `multiply()` and `div()` store the first number and the chosen operation, then clear the display.
- `equal()` reads the second number, performs the stored operation and shows the result.
- `clear()` empties the display.

## Known Limitations

- Only whole numbers (integers) are supported. There is no decimal point button.
- Only one operation at a time. Press `=` before starting a new calculation.
- Dividing by zero, or pressing an operator or `=` with an empty display, raises an error in the console.

## Future Improvements

- Add a decimal point button
- Handle division by zero and empty input with a friendly message
- Allow chained calculations (e.g. `2 + 3 * 4`)
- Add keyboard input support
- Improve the layout and styling

## Author

Your Name

## License

This project is open source and available under the [MIT License](LICENSE).
