import streamlit as st
import pickle
import string
from nltk.corpus import stopwords
import nltk
from nltk.stem.porter import PorterStemmer

ps = PorterStemmer()

# Download necessary NLTK data
nltk.download('punkt')
nltk.download('stopwords')

def transform_text(text):
    text = text.lower()  ## Lower
    text = nltk.word_tokenize(text)  ## Tokenizations
    
    # Removing Special Character
    y = []
    for i in text:
        if i.isalnum():
            y.append(i)
            
    # removing stop words and punchuation
    text = y[:]
    y.clear()
    
    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)
            
    # Stemming
    text = y[:]
    y.clear()
    
    for i in text:
        y.append(ps.stem(i))
    return " ".join(y)

# tfidf = pickle.load(open(r'D:\Ayush\ZyNova Solution\MACHINE-LEARNING PROJECT\Email Spam Classifier\models\vectorizer.pkl', 'rb'))
# model = pickle.load(open(r'D:\Ayush\ZyNova Solution\MACHINE-LEARNING PROJECT\Email Spam Classifier\models\model.pkl', 'rb'))
tfidf = pickle.load(open('vectorizer.pkl', 'rb'))
model = pickle.load(open('model.pkl', 'rb'))

st.title("📧Email/SMS Spam Classifier")

input_sms = st.text_area("Enter The Message")

if st.button('Predict'):
    
    # 1. preprocess
    transformed_sms = transform_text(input_sms)

    # 2. vectorize
    vector_input = tfidf.transform([transformed_sms])

    # 3. predict
    result = model.predict(vector_input) [0]

    # 4. display
    if result == 1:
        st.header("🚨 Spam")
    else:
        st.header("✅ Not Spam")