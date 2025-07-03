# DRY Test Guide for Jarvis-A.I. (Updated)

This guide explains how to quickly and comprehensively test all features of your Jarvis-A.I. assistant, including all advanced GUI features, using automated, unit, voice, GUI, and manual tests.

---

## 1. Run All Core Tests at Once

To run integration and unit tests together:

```sh
python run_assistant.py --test
```
- Runs the integration test harness (`assistant/test_harness.py`)
- Runs all unit tests (`tests/test_commands.py`)
- Prints instructions for running voice and GUI automation tests

---

## 2. Integration Test Harness

Runs a batch of text commands through the assistant's parser and prints/logs the results.

```sh
python assistant/test_harness.py
```

---

## 3. Unit Tests

Runs unit tests for all major command handlers:

```sh
python -m unittest tests/test_commands.py
```

---

## 4. Semi-Automated Voice Testing

Test the assistant's voice recognition using pre-recorded or TTS-generated audio files.

1. Place your `.wav` files (each containing a spoken command) in a directory called `voice_tests/`.
2. Run:
   ```sh
   python assistant/voice_test.py
   ```
3. The script will print the recognized text for each audio file.

---

## 5. GUI Automation Testing

Automate basic GUI interactions using pyautogui.

1. Make sure `pyautogui` is installed:
   ```sh
   pip install pyautogui
   ```
2. Run:
   ```sh
   python assistant/gui_automation.py
   ```
3. The script will launch the assistant, wait for the GUI, and (optionally) perform clicks and typing. Edit the script to add more actions as needed.

---

## 6. Manual GUI Feature Testing

### **A. Task Management**
- Add, edit, delete, and reorder tasks using the Listbox.
- Assign categories/tags and due dates to tasks.
- Use the search bar and category dropdown to filter tasks.
- Double-click a task to open the details panel (add notes, subtasks).
- Use the right-click context menu to edit, delete, or mark as done.
- Drag and drop tasks to reorder them.
- Use the undo/redo buttons to revert or reapply changes.
- Mark a task as done and observe the animated completion effect.

### **B. Sidebar and Customization**
- Add/remove sidebar buttons (if enabled).
- Click the avatar to open the profile/user info panel.
- Use the dark/light mode toggle to switch themes.
- Open the accessibility panel to adjust font size and contrast.
- Use the command palette (Ctrl+Shift+P or sidebar button) to quickly execute commands.
- Click the voice command button (stub) to test integration.
- Click the calendar button (stub) to test calendar sync notification.

### **C. Notifications/Toasts**
- Perform actions (edit, delete, mark as done, undo/redo) and observe notification popups.

### **D. Responsive Layout**
- Resize the window and verify that all widgets adapt and remain usable.

---

## 7. Suggestions for Further Testing
- Test with a variety of task/reminder data (long text, special characters, many items).
- Test accessibility features with different font sizes and contrast settings.
- Test all keyboard shortcuts (e.g., Ctrl+Shift+P for command palette).
- Test on different screen sizes and DPI settings.

---

**Happy testing!** 