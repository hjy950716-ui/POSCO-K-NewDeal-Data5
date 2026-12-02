import numpy as np
import os


def dp(name):
    here=os.path.dirname(os.path.abspath(__file__))
    for c in (os.path.join('data', name),
              os.path.join(here, 'data', name),
              os.path.join(here, '..', 'data', name)):
        if os.path.exists(c):
            return c

    return os.path.join('data', name)


# 10_mct_tool.csv 파일을 읽어서 _peek에 저장
_peek=np.genfromtxt(dp('10_mct_tool.csv'),
                   encoding='utf-8',
                   delimiter=',',
                   skip_header=1)

print('사용데이터', _peek, _peek.dtype, _peek.shape)


# a=col()

# print(a, a.dtype, a.shape)

# print('----------------------')

# x=np.array([2.0, np.nan, 4.0, np.nan])

# nan 몇개인지
# nan이 있을때도 평균을 계산

import numpy as np

x=np.array([2.0, np.nan, 4.0, np.nan])

# nan 몇개인지
print(np.isnan(x).sum())

# nan이 있을때도 평균을 계산
print(np.nanmean(x))

# 일반적인 평균 계산
print(np.mean(x))