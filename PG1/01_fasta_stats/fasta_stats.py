# -*- coding: utf-8 -*-
# ============================================================
# fasta_stats.py · 读 FASTA，统计每条序列的长度和 GC 含量
# 日期：2026-12-08
#
# ── 这个文件是怎么来的 ────────────────────────────────
# 这不是新学的代码。三个函数全部来自你自己写过的文件，原样搬过来：
#   parse_fasta  <- pg1_s4_parse_fasta.py（你 12-04 写对的）
#   count_gc     <- pg1_s5_gc.py（你 12-05 写对的）
#   gc_ratio     <- pg1_s5_gc.py（你 12-05 写对的）
# 阿砚只加了 print_table 和 main 两段，负责把它们串起来。
#
# 为什么这么做：路线表里动作 9「写 README」写明是「无新符号」，
# 不该再让你写代码。把零件拼成工具是编排欠的账，这次一次还清。
#
# ── 怎么跑 ────────────────────────────────────────────
#   python fasta_stats.py real_style.fasta
#   python fasta_stats.py multi_line.fasta
# ============================================================

import sys
import os


# ===== 零件 1 · 读 FASTA（原样搬自 pg1_s4_parse_fasta.py）=====

def parse_fasta(path):
    """读 FASTA 文件，返回 {序列名: 序列内容}。"""

    # ---- 零件 1（台阶 2）：先建空字典 ----
    result = {}

    # ---- 零件 2（台阶 1）：打开文件，切成行 ----
    with open(path, encoding="utf-8") as f:
        lines = f.read().split()

    # ---- 准备一个变量，记住"现在在拼哪条序列"（一开始没有，给空串）----
    current_name = ""

    # ---- 零件 3（台阶 1）：一行一行走 ----
    for line in lines:

        # 第 1 件事：去掉行尾空白（这行已经切好了，不用再切）
        line = line.strip()

        # 第 2 件事：以 > 开头 -> 这是新序列名
        if line.startswith(">"):
            current_name = line[1:]          # line[1:] = 从第 2 个字符开始，即去掉 >
            result[current_name] = ""               # 字典里给这个名字开一个空串
        else:
            # 第 3 件事：不是名字 -> 接到当前序列后面（台阶 3 的 +=）
            result[current_name] += line

    return result


# ===== 零件 2 · 数 GC（原样搬自 pg1_s5_gc.py）=====

def count_gc(seq):
    """数一段序列里 G 和 C 一共有几个，返回这个【整数】。"""
    X = seq.count("G")
    Y = seq.count("C")
    M = X + Y
    return M


# ===== 零件 3 · GC 比例（原样搬自 pg1_s5_gc.py）=====

def gc_ratio(seq):
    """算 GC 占整条序列的比例，返回【小数】。"""
    L = len(seq)
    p = count_gc(seq) / L
    return p


# ===== 零件 4 · 打印成表（阿砚写的，负责串起来）=====

def print_table(data):
    """把 {名字: 序列} 打成一列对齐的表。"""
    print("%-12s%6s%6s%8s" % ("名字", "长度", "GC数", "GC%"))
    for name, seq in data.items():
        L = len(seq)
        G = count_gc(seq)
        p = gc_ratio(seq) * 100
        print("%-12s%6d%6d%8.1f" % (name, L, G, p))


# ===== 主程序（阿砚写的）=====

def main():
    if len(sys.argv) < 2:
        print("用法：python fasta_stats.py <某个.fasta文件>")
        print("例如：python fasta_stats.py real_style.fasta")
        return

    path = sys.argv[1]
    if not os.path.exists(path):
        print("找不到文件：%s" % path)
        return

    try:
        data = parse_fasta(path)
    except Exception as e:
        print("读文件出错 -> %s: %s" % (type(e).__name__, e))
        return

    if not data:
        print("这个文件里没读到任何序列")
        return

    print_table(data)


if __name__ == "__main__":
    main()
