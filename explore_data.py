import pandas as pd
import numpy as np

# 读取三个数据文件
print("=" * 80)
print("附件1：蔬菜品类商品信息")
print("=" * 80)
df1 = pd.read_excel('附件1.xlsx')
print(f"数据形状: {df1.shape}")
print(f"列名: {df1.columns.tolist()}")
print(f"\n前5行数据:")
print(df1.head())
print(f"\n数据类型:")
print(df1.dtypes)
print(f"\n数据描述:")
print(df1.describe())

print("\n" + "=" * 80)
print("附件2：销售流水明细")
print("=" * 80)
df2 = pd.read_excel('附件2.xlsx')
print(f"数据形状: {df2.shape}")
print(f"列名: {df2.columns.tolist()}")
print(f"\n前5行数据:")
print(df2.head())
print(f"\n数据类型:")
print(df2.dtypes)
print(f"\n数据描述:")
print(df2.describe())

print("\n" + "=" * 80)
print("附件3：批发价格数据")
print("=" * 80)
df3 = pd.read_excel('附件3.xlsx')
print(f"数据形状: {df3.shape}")
print(f"列名: {df3.columns.tolist()}")
print(f"\n前5行数据:")
print(df3.head())
print(f"\n数据类型:")
print(df3.dtypes)
print(f"\n数据描述:")
print(df3.describe())

# 查看缺失值
print("\n" + "=" * 80)
print("缺失值统计")
print("=" * 80)
print("附件1缺失值:")
print(df1.isnull().sum())
print("\n附件2缺失值:")
print(df2.isnull().sum())
print("\n附件3缺失值:")
print(df3.isnull().sum())

# 查看唯一值
print("\n" + "=" * 80)
print("数据唯一值统计")
print("=" * 80)
if '分类名称' in df1.columns:
    print(f"附件1中的分类名称: {df1['分类名称'].unique()}")
if '单品编码' in df1.columns:
    print(f"附件1中单品数量: {df1['单品编码'].nunique()}")
if '单品编码' in df2.columns:
    print(f"附件2中单品数量: {df2['单品编码'].nunique()}")
if '单品编码' in df3.columns:
    print(f"附件3中单品数量: {df3['单品编码'].nunique()}")
