from pathlib import Path
import pandas as pd
import joblib
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
ROOT = Path(__file__).resolve().parent

def train():
    df = pd.read_csv(ROOT / 'messages.csv').dropna().drop_duplicates('message')
    assert set(df.label) == {'normal', 'advertisement', 'spam'}
    x, xt, y, yt = train_test_split(df.message, df.label, test_size=.25, random_state=42, stratify=df.label)
    model = make_pipeline(TfidfVectorizer(ngram_range=(1,2), sublinear_tf=True), MultinomialNB(alpha=.3))
    model.fit(x,y)
    print('Illustrative synthetic holdout only:')
    print(classification_report(yt, model.predict(xt), zero_division=0))
    model.fit(df.message, df.label)
    joblib.dump(model, ROOT / 'model.joblib')

if __name__ == '__main__':
    train()
