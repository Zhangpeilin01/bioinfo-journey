# -*- coding: utf-8 -*-
# ============================================================
# fasta_stats.py · 读 FASTA，统计每条序列的长度和 GC 含量
#
# ── 做什么 ────────────────────────────────────────────
# 输入一个 FASTA 文件，输出一张表：每条序列的名字、长度、
# G+C 的个数、以及 GC 占百分之几。
#
# ── 怎么跑 ────────────────────────────────────────────
#   python fasta_stats.py real_style.fasta
#   python fasta_stats.py multi_line.fasta
#
# 文件名作为命令行参数传进来；不传会打印用法提示。
# ============================================================

import sys
import os


# ===== 读 FASTA =====

def parse_fasta(path):
    """读 FASTA 文件，返回 {序列名: 序列内容}。"""

    # 先建一个空字典，准备往里存
    result = {}

    # 打开文件，按空白切分（split() 不传参数时会把换行、空格一起去掉）
    with open(path, encoding="utf-8") as f:
        lines = f.read().split()

    # 记住"现在在拼哪条序列"（一开始没有，给空串）
    current_name = ""

    for line in lines:

        # 去掉行尾空白
        line = line.strip()

        # 以 > 开头 -> 这是新序列名
        if line.startswith(">"):
            current_name = line[1:]          # line[1:] = 从第 2 个字符开始，即去掉 >
            result[current_name] = ""         # 给这个名字开一个空串
        else:
            # 不是名字 -> 接到当前序列后面
            result[current_name] += line

    return result


# ===== 数 GC =====

def count_gc(seq):
    """数一段序列里 G 和 C 一共有几个，返回整数。"""
    X = seq.count("G")
    Y = seq.count("C")
    M = X + Y
    return M


# ===== GC 比例 =====

def gc_ratio(seq):
    """算 GC 占整条序列的比例，返回 0~1 的小数。"""
    L = len(seq)
    p = count_gc(seq) / L
    return p


# ===== 打印成表 =====

def print_table(data):
    """把 {名字: 序列} 打成一列对齐的表。"""
    print("%-12s%6s%6s%8s" % ("名字", "长度", "GC数", "GC%"))
    for name, seq in data.items():
        L = len(seq)
        G = count_gc(seq)
        p = gc_ratio(seq) * 100
        print("%-12s%6d%6d%8.1f" % (name, L, G, p))


# ===== 主程序 =====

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
