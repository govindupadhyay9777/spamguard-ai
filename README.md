# SpamGuard AI
Three-class English SMS classification using Flask, TF-IDF and Multinomial Naive Bayes.

## Run locally
```bash
python -m pip install -r requirements.txt
python train.py
python app.py
```
Open http://127.0.0.1:5000. No API key or dataset download required.

## Dataset and limitations
`messages.csv` contains 72 original synthetic examples, 24 per class. Normal includes personal and transactional messages; advertisement includes legitimate marketing; spam includes suspected scams and deceptive messages. Unsolicited advertising can also be spam in reality. Text alone cannot establish consent or sender legitimacy. This is a learning prototype, not a security tool. Model scores are uncalibrated. The printed holdout report is illustrative, not real-world accuracy. Replace or expand the dataset with independently labeled real messages before practical use. Do not include private SMS in a public repository.

## Training
A stratified holdout is evaluated before fitting the final pipeline on all examples. Retrain after editing the CSV. Never load untrusted joblib files.
