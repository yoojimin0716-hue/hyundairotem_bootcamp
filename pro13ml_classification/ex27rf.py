# RandomForest 분류 알고리즘 
## 머신러닝에서 분류(Classification)와 회귀(Regression)분석에 널리 사용되는 
# 강력한 앙상블(Ensemble) 학습 알고리즘 입니다. 
# 여러 개의 결정 트리(Decision Tree)를 생성하고, 이들의 예측 결과를 종합하여 
# 최종적인 분류 결과를 도출합니다. 
# 앙상블 기법중 배깅(Bagging, Bootstrap Aggregation)을 사용 
# 복수의 샘플 데이터와 DicisionTree 를 학습 시키고 결과를 집계하는 방식 
# 참고 : 우수한 성능은 Boosting, 과적합이 걱정 된다면 Bagging 

import pandas as pd 
import numpy as np 
from sklearn.ensemble import RandomForestClassifier 
from sklearn.model_selection import train_test_split,cross_val_score
from sklearn.metrics import accuracy_score

df = pd.read_csv("https://raw.githubusercontent.com/pykwon/python/refs/heads/master/testdata_utf8/titanic_data.csv")
print(df.head(2))
print(df.info())
print(df.shape)
print(df.isnull().any())

df = df.dropna(subset=['Pclass','Age','Sex'])
df_x = df[['Pclass','Age','Sex']].copy()
print(df_x.head(3))
# 전처리 -- Sex열(male, female) --> Label Encoding(문자범주형 -> 정수)
from sklearn.preprocessing import LabelEncoder
encoder = LabelEncoder()
df_x['Sex'] = df_x['Sex'].astype('object')
df_x.loc[:,'Sex'] = encoder.fit_transform(df_x['Sex'])
print(df_x.head(3))

df_y = df['Survived']
print(df_y.head(3))

print()
train_x, test_x, train_y, test_y = train_test_split(df_x, df_y, test_size=0.3, random_state=12)
print(train_x.shape,test_x.shape,train_y.shape,test_y.shape)        # (499, 3) (215, 3) (499,) (215,)

# 모델 생성 
model = RandomForestClassifier(criterion='gini', n_estimators=500, random_state=12)
# criterion='entropy' 도 가능, DecisionTree의 갯수 --> n_estimators=100이 기본 
print(model)
model.fit(train_x,train_y)

pred = model.predict(test_x)
print('예측 값 : ',pred[:5])
print('실제값 : ',np.array(test_y[:5]))
print('맞춘 갯수 : ', sum(test_y == pred))
print('전체 대비 맞춘 비율 : ', sum(test_y == pred)/ len(test_x))
print('분류 정확도 : ',accuracy_score(test_y,pred))

# 교차검증 (KFold)
cross_vali = cross_val_score(model, df_x, df_y, cv=5)
print(cross_vali)
print('교차 검증 평균 정확도 : ', np.round(np.mean(cross_vali),4))   

# RandomForestclassifier는 중요 변수 제공 
print('중요 변수 확인하기 ------------')
print('특성(변수,feature) 중요도 : ', model.feature_importances_)
# feature_importances : 각 특성이 예측에 기여한 정도(중요도)를 수치로 변환
# 중요도 값의 합은 1.0, 수치가 클수록 해당 변수가 불순도 감소에 더 많이 기여함.

import matplotlib.pyplot as plt 
n_features = df_x.shape[1]
plt.barh(range(n_features), model.feature_importances_, align='center')
plt.xlabel('변수별 중요도 점수')
plt.ylabel('독립변수')
plt.yticks(np.arange(n_features),df_x.columns)
plt.show()
plt.close()

print('전체 변수 대상으로 중요도 확인')
# Ticket, Cabin, Embarked : 문자형 - 바로 사용 불가능 
# PassengerId, Name : survived와 상관없음

df_imsi = df[['Pclass','Age','Sex','Fare','SibSp','Parch']].copy()
df_imsi['Sex'] = df_imsi['Sex'].astype('object')
df_imsi['Sex'] = encoder.fit_transform(df_imsi['Sex'])
train_x,test_x,train_y,test_y = train_test_split(df_imsi,df_y, test_size=0.3, random_state=12)
model.fit(train_x,train_y)

importances = model.feature_importances_

# 칼럼명 + 중요도 
feature_df = pd.DataFrame({
    'feature' : df_imsi.columns,
    'importance' : importances
}).sort_values(by='importance',ascending=False)

print(feature_df)


# 시각화 
import seaborn as sns

plt.figure(figsize=(8,5))
sns.barplot(x='importance',y='feature',data=feature_df, orient='h')
plt.xlabel('변수별 중요도 점수')
plt.ylabel('독립변수')
# y축 변수명은 seaborn이 feature 열로 자동 표시 (n_features=3용 yticks를 쓰면 6개 막대의 이름이 틀어짐)
plt.show()
plt.close()