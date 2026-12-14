from flask import Flask, render_template, request
from pathlib import Path
import joblib
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 65536
path = Path(__file__).with_name('model.joblib')
model = joblib.load(path) if path.exists() else None
@app.route('/', methods=['GET','POST'])
def home():
    message, result, error, scores = '', None, None, []
    if request.method == 'POST':
        message = request.form.get('message','').strip()
        if not message or len(message)>5000:
            error = 'Enter a message between 1 and 5000 characters.'
        elif model is None or set(model.classes_) != {'normal','advertisement','spam'}:
            error = 'Run python train.py and restart the server.'
        else:
            result = str(model.predict([message])[0])
            scores = [(str(c), round(float(p)*100,1)) for c,p in zip(model.classes_,model.predict_proba([message])[0])]
    return render_template('index.html', message=message, result=result, error=error, scores=scores)
if __name__ == '__main__':
    app.run()
