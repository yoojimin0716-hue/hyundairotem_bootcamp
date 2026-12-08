from scipy import stats 
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 

# IQ에 따른 시험 점수 예측 
score_iq = pd.read_csv("https://raw.githubusercontent.com/pykwon/python/refs/heads/master/testdata_utf8/score_iq.csv")
print(score_iq.head(3))
print(score_iq.info())
x = score_iq.iq 
y = score_iq.score
print(x[:3])
print(y[:3])

print('상관계수 : ', np.corrcoef(x,y)[0,1])
print(score_iq[['iq','score']].corr())

# plt.scatter(x,y)
# plt.show()

# 단순 선형 회귀 분석 모델 생성 - 인과관계가 있다는 가정하에 진행
model = stats.linregress(x,y)
print(model)

# LinregressResult(slope= 0.6514309527270086, intercept = -2.8564471221976078, rvalue= 0.88222, pvalue = 2.8476895206670203e-50 )
# 단순 선형회귀 분석만 가능(다중회귀 x), 예측함수(predict) X 
print('가중치 : ', model.slope)
print('편향 : ', model.intercept)
print('p - value : ', model.pvalue)

plt.scatter(x,y)
plt.plot(x,model.slope * x + model.intercept,c='r')
plt.show()
# predict() 지원 안함 

newdf = pd.DataFrame({'iq' : [55,66,77,88,150]})
print('점수예측 : ',np.polyval([model.slope, model.intercept], newdf).ravel())
