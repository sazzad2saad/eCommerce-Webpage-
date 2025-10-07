import os
from website import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug = os.environ.get('FLASK_DEBUG', 'False') == 'True', port=int(os.environ.get('PORT', 5000)), host='0.0.0.0')
