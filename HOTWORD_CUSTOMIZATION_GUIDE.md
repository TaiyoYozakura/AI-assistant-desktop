# Hotword (Wake Word) Customization Guide for Jarvis-A.I.

This guide explains how to change the wake word (hotword) for your Jarvis-A.I. assistant using the Porcupine engine. You can use built-in keywords (like "jarvis", "bumblebee") or create your own custom wake word.

---

## 1. Using Built-in Wake Words

Porcupine provides several built-in wake words. To use them:

1. Open `assistant/main.py` in a text editor.
2. Find the Porcupine initialization section:
   ```python
   porcupine = pvporcupine.create(
       access_key=config['porcupine_access_key'],
       keywords=["jarvis", "bumblebee"],  # Add or remove built-in keywords here
       sensitivities=[0.7, 0.7]             # Adjust sensitivity for each keyword
   )
   ```
3. You can add or remove keywords from the `keywords` list. Supported built-in keywords include:
   - "jarvis"
   - "bumblebee"
   - "picovoice"
   - "porcupine"
   - "americano"
   - "blueberry"
   - "grapefruit"
   - "grasshopper"
   - "terminator"
   (See the [Porcupine documentation](https://picovoice.ai/docs/quick-start/porcupine-python/) for the full list.)
4. Save the file and restart the assistant. The assistant will now respond to any of the listed wake words.

---

## 2. Using a Custom Wake Word

To use your own custom wake word:

### Step 1: Generate a Custom Wake Word File
1. Go to the [Picovoice Console](https://console.picovoice.ai/).
2. Sign up or log in.
3. Select "Porcupine" and create your custom wake word (choose language and platform).
4. Download the generated `.ppn` file for your OS (e.g., Windows).

### Step 2: Add the Custom Keyword File
1. Place the downloaded `.ppn` file in the `assistant/keywords/` directory of your project.

### Step 3: Update the Code
1. In `assistant/main.py`, change the Porcupine initialization to use your custom keyword file:
   ```python
   porcupine = pvporcupine.create(
       access_key=config['porcupine_access_key'],
       keyword_paths=["assistant/keywords/YOUR_KEYWORD_FILE.ppn"],
       sensitivities=[0.7]
   )
   ```
   - Replace `YOUR_KEYWORD_FILE.ppn` with the actual filename.
   - You can use multiple custom keywords by adding more paths and sensitivities.

### Step 4: Restart the Assistant
- Save your changes and restart the assistant.
- Say your custom wake word to activate Jarvis-A.I.

---

## 3. Troubleshooting
- **Wake word not detected?**
  - Check that your microphone is working and selected as the default input device.
  - Make sure the `.ppn` file is for the correct OS and language.
  - Try increasing the sensitivity (e.g., `0.9`).
  - Test with a built-in keyword to confirm your setup works.
- **Multiple wake words:**
  - You can mix built-in and custom keywords by using both `keywords` and `keyword_paths` arguments (see Porcupine docs for advanced usage).

---

## 4. Resources
- [Picovoice Console](https://console.picovoice.ai/)
- [Porcupine Python Quick Start](https://picovoice.ai/docs/quick-start/porcupine-python/)
- [Porcupine Wake Word List](https://github.com/Picovoice/porcupine#built-in-keywords)

---

If you have any issues, check the logs for errors or consult the official Picovoice documentation. 