# 作业题四：
# 离散无记忆信源S：{s1, s2},概率空间为:{0.2，0.8}。
# （1） 对S进行三次扩展并进行霍夫曼编码，信道码符号为{0，1，2}，写出全部码字并计算平均码长。
# （2） 对S进行四次扩展并进行霍夫曼编码，信道码符号为{0，1，2}，写出全部码字并计算平均码长。
# （3） 对S进行N次扩展并进行霍夫曼编码, 求平均码长的极限。

import math
import numpy as np
from copy import copy


def expand(X, n):
    keys = list(X.keys())
    values = list(X.values())
    
    for step in range(n-1):
        key_temp = []
        value_temp = [] 
        for i in range(len(keys)):
            current_key = keys[i]
            current_val = values[i]
            for key_x, value_x in X.items():
                key_temp.append(f'{current_key}{key_x}')
                value_temp.append(current_val * value_x)
        
        keys = key_temp
        values = value_temp

    return dict(zip(keys, values))


def haffuman(Y, n):
    nodes = sorted(Y.items(), key=lambda x: x[1], reverse=True)
    code = {key: '' for key in Y.keys()}  
    if len(nodes) % 2 ==0:
        nodes.append(('x' * n, 0))

    while len(nodes) > 1:
        node3, node2, node1 = nodes.pop(-1), nodes.pop(-1), nodes.pop(-1)
        k1, v1 = node1
        k2, v2 = node2
        k3, v3 = node3

        new_k = k1 + k2 + k3
        new_v = v1 + v2 + v3

        parts = [k1[i:i+n] for i in range(0, len(k1), n)]
        for k in parts:
            if k in code:
                code[k] = '0' + code[k]

        parts = [k2[i:i+n] for i in range(0, len(k2), n)]
        for k in parts:
            if k in code:
                code[k] = '1' + code[k]

        parts = [k3[i:i+n] for i in range(0, len(k3), n)]
        for k in parts:
            if k in code:
                code[k] = '2' + code[k]

        nodes_temp = []
        for idx, temp in enumerate(nodes):
            if new_v > temp[1]:
                nodes_temp.append((new_k, new_v))
                nodes_temp.extend(nodes[idx:])
                break

            nodes_temp.append(temp)
            if idx == len(nodes)-1:
                nodes_temp.append((new_k, new_v))
        
        nodes = nodes_temp

    return code


def avg_length(code, X_expand):
    avg = 0.0
    for key in code:
        avg += X_expand[key] * len(code[key])
    return round(avg, 4)


def show(src_dict, code_dict):
    print(f"{'信源符号':<10}{'概率':<10}{'码字':<8}{'码长':<6}")
    print("-" * 40)
    for sym, prob in src_dict.items():
        cod = code_dict[sym]
        l = len(cod)
        print(f"{sym:<10}   {prob:<10.4f}   {cod:<8}    {l:<6}")



X = {'s1': 0.2, 's2': 0.8}
p1, p2 = 0.2, 0.8
H = -(p1 * math.log2(p1) + p2 * math.log2(p2))
limit_L = H / math.log2(3)

# (1) 三次扩展信源
print("===== (1) 三次扩展(3次扩展，三进制霍夫曼0,1,2) =====")
n3 = 3
X3 = expand(X, n3)
code3 = haffuman(X3, 2*n3)
show(X3, code3)
L3_all = avg_length(code3, X3)
L3_per = round(L3_all / n3, 5)
err3 = round(L3_per - limit_L, 5)
print(f"扩展符号平均码长: {L3_all}")
print(f"单符号平均码长: {L3_per}，与极限差值: {err3}\n")

# (2) 四次扩展信源
print("===== (2) 四次扩展(4次扩展，三进制霍夫曼0,1,2) =====")
n4 = 4
X4 = expand(X, n4)
code4 = haffuman(X4, 2*n4)
show(X4, code4)
L4_all = avg_length(code4, X4)
L4_per = round(L4_all / n4, 5)
err4 = round(L4_per - limit_L, 5)
print(f"扩展符号平均码长: {L4_all}")
print(f"单符号平均码长: {L4_per}，与极限差值: {err4}\n")

# N=5~15批量计算：N，单符号平均码长，和极限差值
print("===== N=5 ~ 17 扩展编码结果 =====")
print(f"{'N':<6}{'单符号平均码长':<15}{'与极限的差值'}")
print("-" * 35)
for N in range(5, 18):
    Xn = expand(X, N)
    coden = haffuman(Xn, 2*N)
    Ln_total = avg_length(coden, Xn)
    Ln_single = Ln_total / N
    delta = Ln_single - limit_L
    print(f"{N:<6}{Ln_single:<15.5f}        {delta:.5f}")

# (3) 极限说明
print("\n===== (3) 平均码长极限 =====")
print(f"信源熵 H = {round(H,5)} bit/符号")
print(f"三进制编码极限值 L∞ = H/log₂3 = {round(limit_L,5)}")