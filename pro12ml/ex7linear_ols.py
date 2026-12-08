#%%
# 단순선형회귀
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib
import statsmodels.formula.api as smf

# 음료 : 친밀도 적절성 만족도 데이터 이용
df = pd.read_csv("https://raw.githubusercontent.com/pykwon/python/refs/heads/master/testdata_utf8/drinking_water.csv")
print(df.head(3))
print(df.corr()) # 상관계수
#          친밀도     적절성    만족도
# 친밀도  1.000000  0.499209  0.467145
# 적절성  0.499209  1.000000  0.766853
# 만족도  0.467145  0.766853  1.000000


# 음료 적절성과 만족도는 양의 상관관계가 매우 강함.
# 음료 적절성이 만족도에 영향을 준다. 즉, 적절성과 만족도는 원인과 결과의 관계(인과관계)
# 귀무 : 적절성과 만족도는 원인과 결과의 관계가 없다.
# 대립 : 적절성과 만족도는 원인과 결과의 관계가 있다.

model = smf.ols(formula = "만족도 ~ 적절성", data=df).fit()
print(model.summary())
print("parameters :", model.params)
# Intercept    0.778858
# 적절성          0.739276  
print("R-squared :", model.rsquared)    #0.5880 --> 결정계수(설명력) --> 1에 근사할수록 좋은것. 너무 가까우면 기형모델이 됨.
print("P-value :" , model.pvalues)      #1.454388e-09   --> 모델 전체에 대한 pvalue 인과관계가 있다 없다 가설이 뭐가 맞는지 0.05보다작으므로 인과관계가 있다.
print("예측값 :", model.predict()[:5])         # [3.73596305 2.99668687 3.73596305 2.25741069 2.25741069]
print("실제값 :", df.만족도[:5].values) #실제값 : [3              2           4          2          2]

# =======제일 중요한것 =======
# R-squared : 결정계수(설명력) = r제곱 or (1-SSE/SST)
# 독립변수가 종속변수의 분산을 얼마나 잘 설명하는지
# ===========================

# Method : Least Squares(최소제곱법)
# Prob(F-statistic) : 모델 전체에 대한 p-value
# Log-Likelihoood : 확률(어떤 결과가 나올 비율
#                   가능도(우도) : 관측된 결과를 얼마나 잘 설명하는가?
# Covariance Type = nonrobust 강인하지 않은것
# AIC, BIC : 모델 비교용
# 나온 결과값에서 coef(Intercept) = 절편, coef(적절성) = 기울기
# std err = 표준편차
# t = t값
# std err(적절성) => 이 값이 작을수록 좋은것
# t(적절성) => t = 기울기/표준오차 ==> 0.7393/0.038 = 19.340(t값)
# [0.025        0.975] == 신뢰구간
# Omnibus : 유의성
# Skew : 왜도
# Kurtosis : 첨도
# Durbin-Waston == 잔차의 독립성 확인, 2에 근사하면 좋음
# Jarque-Bera(JB) == 정규분포 확인. Prob(JB)가 0에 근사하면 좋음
# Cond. NO.(조건수) : 다중공선성 확인용. 값이 크면 의심

plt.scatter(df.적절성, df.만족도)
#기울기     절편
slope, intercept = np.polyfit(df.적절성, df.만족도, 1)
plt.plot(df.적절성, slope * df.적절성 + intercept, c ="blue")
plt.show()

print("\n실제값과 예측값 비교")
result_df = pd.DataFrame({"실제값":df["만족도"], "예측값":model.predict(), "잔차":model.resid})
print(result_df.head(10).round(3))

# 회귀모델 평가지표 : 결정계수(설명력), 예측오차(MAE,MSE,RMSE)
# 모델 오차로 평가
print(f'RSS : {model.ssr:.4f}')   # 잔차 제곱합 RSS : 74.4092
print(f'MSE : {np.mean(model.resid ** 2):.4f}')   # MSE : 0.2819
print(f'RMSE : {np.sqrt(np.mean(model.resid ** 2)):.4f}')   # RMSE : 0.5309
# RSS 는 오차를 제곱해서 전부 더한 값, MSE는 그것을 평균 낸값, RSME는 다시 원래 단위로 바꾼값 
# 세 지표 모두 작을수록 예측 오차가 작지마느 실제 모델의 오차 규모를 이해하기에는 RSME가 가장 직관적 
# LinearRegression 과 OLS는 RSS가 최소가 되는 회귀직선을 구한다. 
# 그리고 완성된 모델이 얼마나 정확하게 예측하는지는 MSE, RMSE 등의 지표로 평가한다. 

# 생성된 모델로 새로운 x값에 대한 예측 결과를 출력(정량적 분석)
new_data = pd.DataFrame({'적절성':[3.123,4.123,5.123]})
new_pred = model.predict(new_data)
print(pd.DataFrame({'적절성':new_data['적절성'],'예측만족도':new_pred}).round(3))








