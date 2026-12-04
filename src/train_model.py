
import joblib
from sklearn import pipeline
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression, LinearRegression


def train_model(train_X, train_Y):

    pipeline = Pipeline([("tfidf", TfidfVectorizer(min_df = 15, ngram_range=(1, 2), stop_words="english")), ("model", LogisticRegression(max_iter=1000))])

    pipeline.fit(train_X, train_Y)


    return pipeline 


def train_model_reg(train_X, train_Y):

    pipeline = Pipeline([("tfidf", TfidfVectorizer(min_df = 15, ngram_range=(1, 2), stop_words="english")), ("model", LinearRegression())])

    pipeline.fit(train_X, train_Y)


    return pipeline 



# vectorizer = TfidfVectorizer(min_df = 15, ngram_range=(1, 2), stop_words="english")
# X_train = vectorizer.fit_transform(train_X)

# model = LogisticRegression(max_iter=1000)
# model.fit(X_train, train_Y)

# return model 

