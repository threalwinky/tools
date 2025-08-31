from flask import *
import readline
import html

app = Flask(__name__)

def setup_history():
    readline.parse_and_bind("tab: complete")
    readline.parse_and_bind("set editing-mode emacs")
    readline.parse_and_bind('"\\e[A": history-search-backward')
    readline.parse_and_bind('"\\e[B": history-search-forward')

with app.app_context():
    setup_history()
    while True:
        try:
            s = input('> ')
            if not (s.startswith('{{') and s.endswith('}}')):
                s = '{{' + s + '}}'
            print("[*] Your payload:", s)

            try:
                p = render_template_string(s)
                p = html.unescape(p)
                print("[*] Rendered completely:", p)
            except Exception as e:
                print("[*] Failed to render:", e)
        except (KeyboardInterrupt, EOFError):
            print("\nExiting...")
            break
