# 作业题五：
# 如果二进制信息序列{0，1}进行如下线性分组编码：00编码为00000，01编码为01101，10编码为10111，11编码为11010. 然后进行二进制对称信道的传输。
# （1）写出生成矩阵G和一致校验矩阵H；
# （2）构造标准阵列译码表；
# （3）当接收序列为00110，求对应的错误图样并译码.

import numpy as np


def calculate(array):
    return array % 2

def generate_G(W):
    G = W.copy()
    return np.array(G)

def generate_H(G):
    k, n = G.shape
    G_T = G[:, k:].T
    H_e = np.eye(n - k).astype(int)
    H = np.hstack((G_T, H_e))
    return H

def generate_Z(W):
    n = len(W)
    total = 1 << n
    result = []
    for i in range(total):
        bits = []
        for j in range(n - 1, -1, -1):
            bits.append((i >> j) & 1)
        result.append(bits)
    result.sort(key=sum)  # 按 1 的数量排序
    return result

def translate_dict(W0, W1, W2, W3):
    total_num = len(np.unique([W0, W1, W2, W3])) ** len(W0)
    print(f"\n总的编码数: {total_num}")
    W0_list = [W0]
    W1_list = [W1]
    W2_list = [W2]
    W3_list = [W3]

    one_list = generate_Z(W0)
    for step, one in enumerate(one_list):
        temp = []
        for idx in range(len(W0_list)):
            temp.append(W0_list[idx])
            temp.append(W1_list[idx])
            temp.append(W2_list[idx])
            temp.append(W3_list[idx])

        if any(np.array_equal(one, lst) for lst in temp):
            continue

        if len(W0_list) + len(W1_list) + len(W2_list) + len(W3_list) >= total_num:
            break

        W0_list.append(calculate(np.array(W0) + np.array(one)).tolist())
        W1_list.append(calculate(np.array(W1) + np.array(one)).tolist())
        W2_list.append(calculate(np.array(W2) + np.array(one)).tolist())
        W3_list.append(calculate(np.array(W3) + np.array(one)).tolist())

    return W0_list, W1_list, W2_list, W3_list


def err_pattern(received):
    if any(np.array_equal(np.array(received), np.array(lst)) for lst in W0_list):
        W = W0
    elif any(np.array_equal(np.array(received), np.array(lst)) for lst in W1_list):
        W = W1
    elif any(np.array_equal(np.array(received), np.array(lst)) for lst in W2_list):
        W = W2
    elif any(np.array_equal(np.array(received), np.array(lst)) for lst in W3_list):
        W = W3
    else:
        print(f"\n接收序列: {received}      译码结果: 无法译码      错误图样: 无法确定")
        return None

    print(f"\n接收序列: {received}      译码结果: {W}      错误图样: {calculate(np.array(received) + np.array(W)).tolist()}")
    return calculate(np.array(received) + np.array(W)).tolist()

if __name__ == "__main__":
    W0 = [0, 0, 0, 0, 0]
    W1 = [0, 1, 1, 0, 1]
    W2 = [1, 0, 1, 1, 1]
    W3 = [1, 1, 0, 1, 0]

    G = generate_G([W1, W2])
    H = generate_H(G)

    print("\n生成矩阵 G:")
    print(G)
    print("\n一致校验矩阵 H:")
    print(H)

    W0_list, W1_list, W2_list, W3_list = translate_dict(W0, W1, W2, W3)
    print("\n标准阵列译码表:")
    for i in range(len(W0_list)):
        print(f"W0: {W0_list[i]}, W1: {W1_list[i]}, W2: {W2_list[i]}, W3: {W3_list[i]}")   

    received = [0, 0, 1, 1, 0]
    err_pattern(received=received)
