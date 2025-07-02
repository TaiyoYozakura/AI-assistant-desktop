from flask import Flask, request, render_template_string
from assistant import logger
from assistant.commands import command_parser, apps, websites, tasks, reminders, alarm, screenshot, system, media, translate, weather, wiki, focus, docs

app = Flask(__name__)

LOG_PATH = 'assistant.log'

@app.route('/', methods=['GET', 'POST'])
def index():
    response = ''
    if request.method == 'POST':
        command = request.form['command']
        action, args = command_parser.parse_command(command)
        try:
            if action == 'open_app':
                if len(args) >= 1:
                    apps.open_app(args[0])
                else:
                    response = 'Please specify the app to open.'
            elif action == 'close_app':
                if len(args) >= 1:
                    apps.close_app(args[0])
                else:
                    response = 'Please specify the app to close.'
            elif action == 'open_website':
                if len(args) >= 1:
                    websites.open_website(args[0])
                else:
                    response = 'Please specify the website to open.'
            elif action == 'add_task':
                if len(args) >= 1:
                    tasks.add_task({}, args[0])
                else:
                    response = 'Please specify the task to add.'
            elif action == 'show_tasks':
                tasks.show_tasks({})
            elif action == 'clear_tasks':
                tasks.clear_tasks({})
            elif action == 'add_reminder':
                if len(args) >= 1:
                    reminders.add_reminder({}, args[0])
                else:
                    response = 'Please specify the reminder to add.'
            elif action == 'show_reminders':
                reminders.show_reminders({})
            elif action == 'clear_reminders':
                reminders.clear_reminders({})
            elif action == 'set_alarm':
                if len(args) >= 2:
                    alarm.set_alarm(args[0], args[1])
                else:
                    response = 'Please specify both time and label for the alarm.'
            elif action == 'take_screenshot':
                screenshot.take_screenshot()
            elif action == 'shutdown':
                system.shutdown()
            elif action == 'restart':
                system.restart()
            elif action == 'sleep':
                system.sleep()
            elif action == 'reload_graphics_driver':
                system.reload_graphics_driver()
            elif action == 'translate_text':
                if len(args) >= 2:
                    translate.translate_text(args[0], args[1])
                else:
                    response = 'Please specify the text and target language.'
            elif action == 'get_weather':
                if len(args) >= 1:
                    weather.get_weather(args[0])
                else:
                    response = 'Please specify the city for weather.'
            elif action == 'get_news':
                if len(args) >= 1:
                    weather.get_news(args[0])
                else:
                    weather.get_news('technology')
            elif action == 'search_wikipedia':
                if len(args) >= 1:
                    wiki.search_wikipedia(args[0])
                else:
                    response = 'Please specify the search term for Wikipedia.'
            elif action == 'block_sites':
                focus.block_sites()
            elif action == 'unblock_sites':
                focus.unblock_sites()
            elif action == 'play_audio':
                if len(args) >= 1:
                    media.play_audio(args[0])
                else:
                    response = 'Please specify what to play.'
            elif action == 'open_docs':
                docs.open_docs()
            else:
                response = 'Unknown command.'
            response = f'Executed: {command}'
        except Exception as e:
            logger.error(f"Error handling command '{command}': {e}")
            response = f'Error: {e}'
    with open(LOG_PATH, 'r', encoding='utf-8') as f:
        logs = f.read()[-2000:]
    return render_template_string('''
        <h1>JARVIS-A.I. Dashboard</h1>
        <form method="post">
            <input name="command" style="width:400px;" autofocus>
            <input type="submit" value="Send">
        </form>
        <pre>{{response}}</pre>
        <h2>Recent Logs</h2>
        <pre>{{logs}}</pre>
    ''', response=response, logs=logs)

def run_dashboard():
    app.run(port=5000, debug=False) 