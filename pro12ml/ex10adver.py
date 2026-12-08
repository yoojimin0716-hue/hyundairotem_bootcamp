# *** 선형회귀분석의 기본 충족 조건 ***
# . 선형성 : 독립변수(feature)의 변화에 따라 종속변수도 일정 크기로 변화해야 한다, x,y의 평균적인 관계가 직선형태여야 한다. 
# . 정규성 : 잔차항(오차항)이 정규분포를 따라야 한다.
# . 독립성 : 다중회귀 분석 시  독립변수의 값이 서로 관련되지 않아야 한다, 예) 여성 변수가 자매 관계라면 유전적인 연관성이 높아 좋지 않다. 
# . 등분산성 : 독립변수의 모든 값에 대한 오차들의 분산은 일정해야 한다.
# . 다중공선성 : 다중회귀 분석 시 두 개 이상의 독립변수 간에 강한 상관관계가 있어서는 안된다, 예) 나이와 학년에 대한 신체 구조에 미치는 영향 - 교집합이 너무 크므로 좋지 않다.


# 단순 선형 모델의 적절성 선행조건 실습 - ols 사용 
# 선형성, 정규성, 등분산성 확인

import pandas as pd
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import statsmodels.api 
import koreanize_matplotlib 

advdf = pd.read_csv('https://raw.githubusercontent.com/pykwon/python/refs/heads/master/testdata_utf8/Advertising.csv', usecols=[1,2,3,4])
print(advdf.head(3),advdf.shape)
print(advdf.info())
print(advdf.corr())

#                  tv     radio  newspaper     sales
# tv         1.000000  0.054809   0.056648  0.782224
# radio      0.054809  1.000000   0.354104  0.576223
# newspaper  0.056648  0.354104   1.000000  0.228299
# sales      0.782224  0.576223   0.228299  1.000000

print()
# 단순선형회귀모델 - ols 사용 x:tv, y:sales 
lm = smf.ols(formula='sales ~ tv', data=advdf).fit()
print(f'coeffient : {lm.params}, p-value : {lm.pvalues}, R-squared : {lm.rsquared}')
print(lm.summary())
print(lm.summary().tables[1]) # 회귀계수만 확인
print()
# 예측 
x_new = pd.DataFrame({'tv':advdf.tv[:3]})
print('실제값 : ',advdf.sales[:3].values)       # [22.1 10.4  9.3]
print('예측값 : ',lm.predict(x_new).values.round(1))        #  [18.   9.1  7.9]
print()

# 경험하지 않은 tv 광고비에 대한 sales 예측
m_new2 = pd.DataFrame({'tv':[100,350,780]})
print('예측 상품 판매량  : ',lm.predict(m_new2).values)

# 시각화
plt.scatter(advdf.tv, advdf.sales)
plt.xlabel('tv 광고비')
plt.ylabel('상품 판매량')
plt.plot(advdf.tv, lm.predict(advdf), color='r')
plt.show()

print('모델의 적절성 선행 조건 확인 : 선형성, 정규성, 등분산성')
# 잔차(Residual) : 실제 관측값과 모델이 예측한 값의 차이를 의미 , 모델이 데이터를 얼마나 잘 설명하는지를 보여주는 척도 

fitted = lm.predict(advdf.tv) 
residual = advdf['sales'] - fitted
print('실제값 : ',advdf.sales[:5].values)       # [22.1 10.4  9.3]
print('예측값 : ',fitted[:5].values.round(1))        #
print('잔차 : ',residual[:5].values.round(1))        #  [4.1 1.3 1.4]
print('잔차 평균 : ',residual.mean()) # 잔차 평균 :  -1.1102230246251565e-16

print('잔차의 정규성 : 잔차가 정규성을 따르는지 확인 ')
from scipy.stats import shapiro
import statsmodels.api as sm 
stat, pv =shapiro(residual)
print(f'통계량 : {stat}, p-value : {pv}') # 통계량 : 0.9905, p-value : 0.2133
print('정규성 만족' if pv > 0.05 else '정규성 불만족')
sm.qqplot(residual, line='s')
# QQ plot : 잔차가 정규성을 따르는지 확인
plt.title('잔차의 정규성 확인 - QQ plot')
plt.show()

print('선형성 검정 : 독립변수의 변화에 종속변수도 변화하나 특정한 패턴이 있으면 안됨')
# 독립변수와 종속변수 간에 선형 형태로 적절하게 모델링되었는지 검정 
from statsmodels.stats.diagnostic import linear_reset
reset_result = linear_reset(lm,power=2,use_f=True)
print('reset_result 결과 : ', reset_result.pvalue) # reset_result 결과 :  0.0557
print('선형성 만족' if reset_result.pvalue > 0.05 else '선형성 불만족')

# 시각화 
sns.regplot(x=fitted, y=residual, lowess=True, line_kws={'color':'red'})
plt.plot([fitted.min(), fitted.max()], [0,0],'--', color='black')
plt.xlabel('예측값')
plt.ylabel('잔차')  
plt.show()

print('등분산성 검정 : 독립변수의 값에 관계 없이 오차항의 분산이 일정한지 확인')
# 회귀 모델의 예측값이 달라져도 실제값과 예측값 사이의 오차가 비슷할 정도로 흩어지는지 확인 
from statsmodels.stats.diagnostic import het_breuschpagan
bp_test = het_breuschpagan(residual, sm.add_constant(advdf['tv']))
bp_stat, bp_pvalue = bp_test[0], bp_test[1]
print(f'breusch-pagan test 결과 : 통계량:{bp_stat}, p-value:{bp_pvalue}')
print('등분산성 만족 : ', '예' if bp_pvalue > 0.05 else '아니오') # 등분산성

# 시각화 
sns.scatterplot(x=advdf['tv'], y=residual)
plt.axhline(y=0, color='r', linestyle='--') # 잔차가 0인 기준선 
plt.xlabel('tv 광고비')
plt.ylabel('잔차')
plt.grid(alpha=0.3)
plt.show()

print()
# 참고 : Cook's distance - 특정 데이터가 회귀 모델에 얼마나 영향을 주는지 확인 
# 영향력있는 관측지 (이상치, outlier) 를 탐지하는 진단 방법 
# 데이터가 적을 때 , 이상치가 의심 스러울때 모델 결과가 이상하게 나올때 .. 확인 
from statsmodels.stats.outliers_influence import OLSInfluence
cd, _ = OLSInfluence(lm).cooks_distance

# 쿡 거리가 가장 큰 5개 확인 
print(cd.sort_values(ascending=False).head())
print(advdf.iloc[[35,178,25,175,131]])
#         tv  radio  newspaper  sales
# 35   290.7    4.1        8.5   12.8
# 178  276.7    2.3       23.7   11.8
# 25   262.9    3.5       19.5   12.0
# 175  276.9   48.9       41.8   27.0
# 131  265.2    2.9       43.0   12.7

# 대부분 tv 광고비는 매우 높은데 반해 sales가 낮음 - 모델이 예측하기 어렵다. 

# 시각화 
fig = sm.graphics.influence_plot(lm,alpha=0.05, criterion="cooks")
plt.show()