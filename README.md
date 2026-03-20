# 📩 Spam Message Classifier using NLP & Machine Learning

## 🚀 Overview
This project is a Spam Message Classification system built using Natural Language Processing (NLP) and Machine Learning techniques. It classifies SMS messages as **Spam** or **Not Spam (Ham)** with high accuracy and precision.

---

## 📂 Dataset
- Source: Kaggle SMS Spam Collection Dataset
- Total records: ~5572 messages
- Labels:
  - `0` → Ham (Not Spam)
  - `1` → Spam

---

## 🧹 Data Preprocessing
- Removed unnecessary columns and handled missing values  
- Converted labels into numeric format  
- Applied text preprocessing:
  - Lowercasing  
  - Tokenization  
  - Stopword removal  
  - Punctuation removal  
  - Stemming  

---

## 📊 Exploratory Data Analysis (EDA)
- Analyzed spam vs ham distribution  
- Observed spam messages are generally longer  
- Created visualizations:
  - Histograms  
  - Pairplots  
  - Word clouds  
  - Top word frequency charts  

---

## 🧠 Feature Engineering
- Number of characters  
- Number of words  
- Number of sentences  

---

## 🔢 Text Vectorization
- Used **TF-IDF Vectorizer**
- Limited to top 3000 features for better performance

---

## 🤖 Models Used
- Naive Bayes  
- Random Forest  
- Support Vector Machine (SVM)  
- K-Nearest Neighbors (KNN)  
- Logistic Regression  
- XGBoost  

---

## 📈 Model Performance
- Best Model: **Multinomial Naive Bayes**
  - Accuracy: ~97%  
  - Precision: ~99%  

---

## 🔥 Ensemble Learning
- Implemented:
  - Voting Classifier  
  - Stacking Classifier  

- Final Model: **Voting Classifier**
  - Accuracy: ~97.7%  
  - Precision: **100%**

---

## 🎯 Key Insight
- Precision is prioritized to avoid misclassifying normal messages as spam  
- Ensemble methods improved model performance  

---

## 🛠️ Technologies Used
- Python  
- Scikit-learn  
- NLTK  
- Pandas, NumPy  
- Matplotlib, Seaborn  

---

## 🚀 Future Improvements
- Deploy using Streamlit  
- Improve recall to capture more spam messages  
- Use deep learning models (LSTM, BERT)  

---

## 💼 Conclusion
This project demonstrates how NLP and ML can be used to build an effective spam detection system with high precision, making it suitable for real-world applications.

---

## 👨‍💻 Author
**Ayush Radadiya**