# [two-sample t 검정 : 문제1] 
# 다음 데이터는 동일한 상품의 포장지 색상에 따른 매출액에 대한 자료이다. 
# 포장지 색상에 따른 제품의 매출액에 차이가 존재하는지 검정하시오.
# 수집된 자료 :  
#    blue : 70 68 82 78 72 68 67 68 88 60 80
#    red : 60 65 55 58 67 59 61 68 77 66 66
# [two-sample t 검정 : 문제1]
# 동일한 상품의 포장지 색상에 따른 매출액에 차이가 있는지 검정

# 귀무 : 포장지 색상에 따른 매출액의 평균에 차이가 없다.
# 대립 : 포장지 색상에 따른 매출액의 평균에 차이가 있다.

from scipy import stats
import pandas as pd
import numpy as np

blue = [70,68,82,78,72,68,67,68,88,60,80]
red = [60,65,55,58,67,59,61,68,77,66,66]

print('blue 평균 : ', np.mean(blue))
print('red 평균 : ', np.mean(red))

# 정규성 검정
print('blue 정규성 : ', stats.shapiro(blue).pvalue)
print('red 정규성 : ', stats.shapiro(red).pvalue)

# 등분산성 검정
print('등분산 만족 여부 : ', stats.levene(blue,red).pvalue)

# 독립표본 t검정
result = stats.ttest_ind(blue,red,equal_var=True)
print('result : ', result)

# 해석
# pvalue < alpha 0.05 이므로 귀무가설 기각
# 포장지 색상에 따른 매출액의 평균에 차이가 있다.
 
# [two-sample t 검정 : 문제2]  
# 아래와 같은 자료 중에서 남자와 여자를 각각 15명씩 무작위로 비복원 추출하여 혈관 내의 콜레스테롤 양에 차이가 있는지를 검정하시오.
# 
# 수집된 자료 :   
#   남자 : 0.9 2.2 1.6 2.8 4.2 3.7 2.6 2.9 3.3 1.2 3.2 2.7 3.8 4.5 4 2.2 0.8 0.5 0.3 5.3 5.7 2.3 9.8 
#   여자 : 1.4 2.7 2.1 1.8 3.3 3.2 1.6 1.9 2.3 2.5 2.3 1.4 2.6 3.5 2.1 6.6 7.7 8.8 6.6 6.4
# [two-sample t 검정 : 문제2]
# 남자와 여자를 각각 15명씩 무작위로 비복원 추출하여
# 혈관 내 콜레스테롤 양에 차이가 있는지 검정

# 귀무 : 남자와 여자의 콜레스테롤 양의 평균에 차이가 없다.
# 대립 : 남자와 여자의 콜레스테롤 양의 평균에 차이가 있다.

from scipy import stats
import pandas as pd
import numpy as np

man = [0.9,2.2,1.6,2.8,4.2,3.7,2.6,2.9,3.3,1.2,3.2,2.7,3.8,4.5,4,2.2,0.8,0.5,0.3,5.3,5.7,2.3,9.8]

woman = [1.4,2.7,2.1,1.8,3.3,3.2,1.6,1.9,2.3,2.5,2.3,1.4,2.6,3.5,2.1,6.6,7.7,8.8,6.6,6.4]

# 남녀 각각 15명씩 무작위 비복원 추출
man = pd.Series(man).sample(n=15, replace=False, random_state=1)
woman = pd.Series(woman).sample(n=15, replace=False, random_state=1)

print('남자 자료 : ', man)
print('여자 자료 : ', woman)

print('남자 평균 : ', np.mean(man))
print('여자 평균 : ', np.mean(woman))

# 정규성 검정
print('남자 정규성 : ', stats.shapiro(man).pvalue)
print('여자 정규성 : ', stats.shapiro(woman).pvalue)

# 등분산성 검정
print('등분산 만족 여부 : ', stats.levene(man,woman).pvalue)

# 독립표본 t검정
result = stats.ttest_ind(man,woman,equal_var=True)
print('result : ', result)

# 해석
# pvalue > 0.05이면 귀무가설 채택
# pvalue < 0.05이면 귀무가설 기각
  
 
# [two-sample t 검정 : 문제3]
# DB에 저장된 jikwon 테이블에서 총무부, 영업부 직원의 연봉의 평균에 차이가 존재하는지 검정하시오.
# 연봉이 없는 직원은 해당 부서의 평균연봉으로 채워준다.

# [two-sample t 검정 : 문제3]
# jikwon 테이블에서 총무부와 영업부 직원의
# 연봉 평균에 차이가 있는지 검정
# 연봉이 없는 직원은 해당 부서의 평균연봉으로 채운다.

# 귀무 : 총무부와 영업부 직원의 평균연봉에 차이가 없다.
# 대립 : 총무부와 영업부 직원의 평균연봉에 차이가 있다.

from scipy import stats
import pandas as pd
import numpy as np
import pymysql

config = {
    'host':'127.0.0.1',
    'user':'root',
    'password':'123',
    'database':'test',
    'port':3306,
    'charset':'utf8'
}

conn = pymysql.connect(**config)
cursor = conn.cursor()

sql = '''
select busername, jikwonpay
from jikwon inner join buser on jikwon.busernum=buser.buserno
where busername='총무부' or busername='영업부'
'''
cursor.execute(sql)

# DataFrame에 저장
data = pd.DataFrame(cursor.fetchall(),
                    columns=['busername','jikwonpay'])

print(data.head())
print('결측치 확인 : ', data.isnull().sum())

# 총무부와 영업부 분리
m1 = data[data['busername']=='총무부']
m2 = data[data['busername']=='영업부']

# 연봉만 별도 기억
pay1 = m1['jikwonpay'].astype(float)
pay2 = m2['jikwonpay'].astype(float)

# 연봉이 없는 직원 처리
pay1 = pay1.replace(0,np.nan)
pay2 = pay2.replace(0,np.nan)

pay1 = pay1.fillna(pay1.mean())
pay2 = pay2.fillna(pay2.mean())

print('총무부 평균연봉 : ', np.mean(pay1))
print('영업부 평균연봉 : ', np.mean(pay2))

# 정규성 검정
print('총무부 정규성 : ', stats.shapiro(pay1).pvalue)
print('영업부 정규성 : ', stats.shapiro(pay2).pvalue)

# 등분산성 검정
print('등분산 만족 여부 : ', stats.levene(pay1,pay2).pvalue)

# 독립표본 t검정
result = stats.ttest_ind(pay1,pay2,equal_var=True)
print('result : ', result)

# 해석
# pvalue > 0.05이면 귀무가설 채택
# pvalue < 0.05이면 귀무가설 기각

cursor.close()
conn.close()