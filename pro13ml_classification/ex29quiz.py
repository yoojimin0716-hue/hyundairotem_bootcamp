# [Randomforest 문제1] 
# kaggle.com이 제공하는 'Red Wine quality' 분류 ( 0 - 10)
# 
# dataset은 winequality-red.csv 
# 
# https://www.kaggle.com/sh6147782/winequalityred?select=winequality-red.csv
#  Input variables (based on physicochemical tests):
#  1 - fixed acidity
#  2 - volatile acidity
#  3 - citric acid
#  4 - residual sugar
#  5 - chlorides
#  6 - free sulfur dioxide
#  7 - total sulfur dioxide
#  8 - density
#  9 - pH
#  10 - sulphates
#  11 - alcohol
#  Output variable (based on sensory data):
#  12 - quality (score between 0 and 10)


import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 1. 데이터 불러오기
df = pd.read_csv('winequality-red.csv')

print(df.head(3))
print(df.shape)
print(df.info())
print(df.isnull().sum())

# 2. 독립변수(X), 종속변수(y) 분리
x = df.drop('quality', axis=1)
y = df['quality']

print('품질별 데이터 개수:')
print(y.value_counts().sort_index())

# 3. 학습용 / 테스트용 데이터 분리 (8:2)
x_train, x_test, y_train, y_test = train_test_split(
    x, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 4. RandomForest 분류 모델 생성
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# 5. 모델 학습
model.fit(x_train, y_train)

# 6. 예측
y_pred = model.predict(x_test)

# 7. 모델 성능 평가
print('정확도:', accuracy_score(y_test, y_pred))
print('혼동행렬:')
print(confusion_matrix(y_test, y_pred))
print('분류 보고서:')
print(classification_report(y_test, y_pred, zero_division=0))

# 8. 변수 중요도 확인
importance = pd.Series(
    model.feature_importances_,
    index=x.columns
)

print('변수 중요도:')
print(importance.sort_values(ascending=False))
