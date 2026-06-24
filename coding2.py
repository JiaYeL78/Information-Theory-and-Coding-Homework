# 作业题三：
# 二进制对称信道的错误传递概率为p, N个二进制对称信道构成串联信道，并构成Markov链。
# （1）N=2，3，4，5时，编写程序，画图比较各串联信道的信道容量；
# （2）N=5,但其中第3个二进制对称信道的错误传递概率为0，画图比较各串联信道的信道容量；
# （3）N=5,但其中第3个二进制对称信道的错误传递概率为0.5，画图比较各串联信道的信道容量；
# （4）依据以上结果，说明平均互信息量的不增性原理。

import math
import numpy as np


def get_H(p):
    return -p * math.log2(p) - (1-p) * math.log2(1-p)


def func(p):
    # 假设 信源分布为 1/2
    length = len(p)

    W = [1/2]
    I = [1]
    P = [1]
    

    pn_matrix = np.array([[1, 0], [0, 1]])

    for i in range(0, length):

        p_matrix = np.array([[p[i], 1-p[i]],
                              [1-p[i], p[i]]])
        
        pn_matrix = pn_matrix @ p_matrix

        P.append(pn_matrix[0][0])
        W.append(W[i] * P[i+1] + (1 - W[i]) * (1 - P[i+1]))
        I.append(get_H(W[i+1]) - get_H(P[i+1]))

    return W, I, P



import matplotlib.pyplot as plt


plt.switch_backend('TkAgg')
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False


# (1) 
p1 = [0.1, 0.1, 0.1, 0.1, 0.1]
W1, I1, P1 = func(p1) 
print(f'\n当 p1 = [0.1, 0.1, 0.1, 0.1, 0.1] 时\nI1 = {I1}')

# (2) 
p2 = [0.1, 0.1, 0.0, 0.1, 0.1]
W2, I2, P2 = func(p2)
print(f'\n当 p2 = [0.1, 0.1, 0.0, 0.1, 0.1] 时\nI2 = {I2}')

# (3) 
p3 = [0.1, 0.1, 0.5, 0.1, 0.1]
W3, I3, P3 = func(p3)
print(f'\n当 p3 = [0.1, 0.1, 0.5, 0.1, 0.1] 时\nI3 = {I3}')


N = [0,1,2,3,4,5]

plt.figure(figsize=(10,6))
plt.plot(N, I1, 'o-', linewidth=2.5, markersize=7, label='[0.1, 0.1, 0.1, 0.1, 0.1]')
plt.plot(N, I2, 's-', linewidth=2.5, markersize=7, label='[0.1, 0.1, 0.0, 0.1, 0.1]')
plt.plot(N, I3, '^-', linewidth=2.5, markersize=7, label='[0.1, 0.1, 0.5, 0.1, 0.1]')

plt.xlabel('串联信道级数 N(0为信源)')
plt.ylabel('平均互信息 / 信道容量')
plt.title('二进制对称信道串联信道容量变化曲线')
plt.xticks(N)
plt.ylim(0, 1)
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()



# (1) 
p1 = [0.1, 0.1, 0.1, 0.1, 0.1]
W1, I1, P1 = func(p1) 
print(f'\n当 p1 = [0.1, 0.1, 0.1, 0.1, 0.1] 时\nI1 = {I1}')

# (2) 
p2 = [0.2, 0.2, 0.2, 0.2, 0.2]
W2, I2, P2 = func(p2)
print(f'\n当 p2 = [0.2, 0.2, 0.2, 0.2, 0.2] 时\nI2 = {I2}')

# (3) 
p3 = [0.3, 0.3, 0.3, 0.3, 0.3]
W3, I3, P3 = func(p3)
print(f'\n当 p3 = [0.3, 0.3, 0.3, 0.3, 0.3] 时\nI3 = {I3}')


N = [0,1,2,3,4,5]

plt.figure(figsize=(10,6))
plt.plot(N, I1, 'o-', linewidth=2.5, markersize=7, label='[0.1, 0.1, 0.1, 0.1, 0.1]')
plt.plot(N, I2, 's-', linewidth=2.5, markersize=7, label='[0.2, 0.2, 0.2, 0.2, 0.2]')
plt.plot(N, I3, '^-', linewidth=2.5, markersize=7, label='[0.3, 0.3, 0.3, 0.3, 0.3]')

plt.xlabel('串联信道级数 N(0为信源)')
plt.ylabel('平均互信息 / 信道容量')
plt.title('二进制对称信道串联信道容量变化曲线')
plt.xticks(N)
plt.ylim(0, 1)
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()



# 新增：补充你要求的三组不同错误概率序列
# (1) 递增序列 p = [0.1, 0.2, 0.3, 0.4, 0.45]
p4 = [0.1, 0.2, 0.3, 0.4, 0.45]
W4, I4, P4 = func(p4)
print(f'\n当 p4 = [0.1, 0.2, 0.3, 0.4, 0.45] 时\nI4 = {I4}')

# (2) 递减序列 p = [0.45, 0.4, 0.3, 0.2, 0.1]
p5 = [0.45, 0.4, 0.3, 0.2, 0.1]
W5, I5, P5 = func(p5)
print(f'\n当 p5 = [0.45, 0.4, 0.3, 0.2, 0.1] 时\nI5 = {I5}')

# (3) 随机序列 p = [0.1, 0.45, 0.3, 0.1, 0.2]
p6 = [0.1, 0.45, 0.3, 0.1, 0.2]
W6, I6, P6 = func(p6)
print(f'\n当 p6 = [0.1, 0.45, 0.3, 0.1, 0.2] 时\nI6 = {I6}')

# 画图：三组新序列对比曲线
N = [0,1,2,3,4,5]
plt.figure(figsize=(10,6))
plt.plot(N, I4, 'o-', linewidth=2.5, markersize=7, label='递增 [0.1,0.2,0.3,0.4,0.45]')
plt.plot(N, I5, 's-', linewidth=2.5, markersize=7, label='递减 [0.45,0.4,0.3,0.2,0.1]')
plt.plot(N, I6, '^-', linewidth=2.5, markersize=7, label='随机 [0.1,0.45,0.3,0.1,0.2]')

plt.xlabel('串联信道级数 N(0为信源)')
plt.ylabel('平均互信息 / 信道容量')
plt.title('不同错误概率序列串联信道容量变化')
plt.xticks(N)
plt.ylim(0, 1)
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()