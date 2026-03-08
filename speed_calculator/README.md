# Typing Speed Pro - Professional Typing Speed Calculator

A feature-rich GUI application for testing and improving your typing speed with real-time feedback, multiple difficulty levels, and progress tracking.

## Features

### Core Functionality
- **WPM Calculation** - Words Per Minute calculated in real-time (5 characters = 1 word)
- **Accuracy Tracking** - Percentage of correct characters typed
- **Character Count** - Total characters typed during test
- **Timer** - Tracks time elapsed during each test
- **Error Tracking** - Counts mistakes made while typing

### Enhanced Features
- **Difficulty Levels** - Easy, Medium, and Hard text options
- **Real-time Stats Dashboard** - 5 stat cards showing live statistics
- **Progress Bar** - Visual progress indicator during typing
- **Character Highlighting** - Green for correct, Red for incorrect characters
- **Custom Text** - Enter your own text to practice
- **Test History** - Saves last 50 tests with average statistics
- **Completion Ratings** - Get rated based on performance (Excellent/Great/Good/Keep Practicing)

## Requirements

- Python 3.x
- tkinter (included with Python)

## Installation

No additional installation required. The application uses only standard Python libraries.

## How to Run

```bash
python app.py
```

## How to Use

1. **Start the Application** - Run the application using Python
2. **Select Difficulty** - Choose Easy, Medium, or Hard from the dropdown
3. **Start a Test** - Click "New Test" to get a random text
4. **Type the Text** - Begin typing in the input area
   - Timer starts automatically on first keystroke
   - Stats update in real-time
   - Characters highlight as you type (green=correct, red=incorrect)
5. **Complete the Test** - Finish typing the exact text to complete
6. **View Results** - See your WPM, accuracy, time, and rating
7. **Track Progress** - Click "History" to view past test results

### Buttons
- **New Test** - Generate a new random text to type
- **Reset** - Clear current input and restart timer
- **Custom Text** - Enter your own text for practice
- **History** - View your test history and average statistics

## Difficulty Levels

| Level | Description | Sample Text Length |
|-------|-------------|-------------------|
| Easy | Short sentences | ~30-50 characters |
| Medium | Medium paragraphs | ~80-120 characters |
| Hard | Longer passages | ~150-200 characters |

## Performance Ratings

| WPM | Accuracy | Rating |
|-----|----------|--------|
| 80+ | 95%+ | Excellent! |
| 60+ | 90%+ | Great Job! |
| 40+ | 80%+ | Good Effort! |
| <40 | <80% | Keep Practicing! |

## Files

- `app.py` - Main application file
- `typing_history.json` - Auto-generated file storing test history

## Keyboard Shortcuts

- **Ctrl+A** - Select all text in input area

## Tips for Improving Typing Speed

1. Practice regularly with daily tests
2. Focus on accuracy first, speed will follow
3. Keep your fingers on the home row
4. Don't look at the keyboard while typing
5. Start with Easy difficulty and progress gradually

---

*Built with Python and Tkinter*

