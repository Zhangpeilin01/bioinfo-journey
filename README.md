# bioinfo-journey

> 生物信息学自学记录：用 Python 从零做小工具，每一步都实跑验证。

我是河北农业大学生物信息专业大一学生，这个仓库记录我自学 Python 与生物信息学的过程。原则很简单：**只认产物**——每个项目能运行、有说明、写清边界情况。

## 项目

| 项目 | 做什么 | 技术 |
|---|---|---|
| [01_fasta_stats](PG1/01_fasta_stats/) | 读取 FASTA 文件，统计每条序列的长度与 GC 含量 | Python 标准库 |

## 每个项目包含

- **能运行的代码**：附示例数据，克隆下来即可试
- **README 说明**：用途、用法、输出示例
- **边界情况**：什么输入会让它不好用，全部实测过再写

## 快速开始

```bash
git clone https://github.com/Zhangpeilin01/bioinfo-journey.git
cd bioinfo-journey/PG1/01_fasta_stats
python fasta_stats.py real_style.fasta
```

## 路线

- [x] FASTA 解析与 GC 含量统计
- [ ] CSV 数据处理入口
- [ ] pandas 数据分析
- [ ] 差异表达与火山图
- [ ] GEO 数据复现

## 其他作品

- [生信手册](https://zhangpeilin001.github.io/bioinfo-handbook/)：自建学习手册网站（早期作品，单文件架构导致模块联动失效，核心功能重构中）
- [个人主页](https://github.com/Zhangpeilin01)：方向、作品与路线一览
