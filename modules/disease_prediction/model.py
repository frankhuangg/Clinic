import pandas as pd
from sklearn.naive_bayes import BernoulliNB
from sklearn.model_selection import cross_val_score
import numpy as np

def train_and_evaluate():
    # 1. 載入資料 (請確保路徑正確)
    df = pd.read_csv('modules/disease_prediction/data/dataset_english.csv')
    
    # 假設最後一欄是 Disease，前面是症狀特徵 (0或1)
    X = df.drop('Disease', axis=1)
    y = df['Disease']
    
    # 2. 建立 BernoulliNB 模型
    modelb = BernoulliNB()
    
    # 3. 10-fold 交叉驗證 (重現你的進度報告)
    scores = cross_val_score(modelb, X, y, cv=10, scoring="accuracy")
    print("Cross-Validation Scores:", scores)
    print("Average Accuracy:", np.mean(scores))
    
    # 訓練最終模型
    modelb.fit(X, y)
    return modelb, X.columns

def predict_disease(symptoms_input):

    model, features = train_and_evaluate()

    # test_data = pd.read_csv('modules/disease_prediction/data/test.csv')
    # prediction = model.predict(test_data)
    
    # 這裡回傳假資料作為 Linebot 串接測試
    return "Common Cold (普通感冒)"