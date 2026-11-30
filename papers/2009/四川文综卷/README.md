# 2009 年四川文综卷文综地理 — 来源与验证记录

## 来源表

| 域名 | URL | 访问日期 | 格式 | 用途 |
|---|---|---|---|---|
| blog.sina.com.cn | https://blog.sina.com.cn/s/blog_59be337d0102zonj.html | 2026-11-30 | 网页文字版 | 题干、题号、选项、答案、逐点分值（主源） |
| file.koolearn.com | http://file.koolearn.com/20150429/14302897658770.doc | 2026-11-30 | Word 原文（经 WebFetch 读取） | 1～11 题答案、36 题逐点分值比对 |
| doc88.com | https://www.doc88.com/p-1116888722029.html | 2026-11-30 | 网页文字版 | 1～11 题答案与 36 题分值复核 |
| m.ht88.com | https://m.ht88.com/html/1/238503.htm | 2026-11-30 | 网页文字版 | 第 1～6 题题干辅助核对 |

## 本地文件

- `sources/blog.sina.com.cn.txt` — 新浪博客网页文本（首行 URL，含逐点分值）
- `sources/koolearn.com.txt` — 新东方原卷参考答案可读文本（首行 URL）

## 验证结论

- 双域名验证：blog.sina.com.cn 与 koolearn.com 原卷参考答案的 1～11 题答案完全一致；36 题各小问给分点一致；doc88.com 交叉复核一致。
- 差异：第 4 题经度 ht88.com 版误写为东经，据沿 36°N 北美大陆温度变化的解析以 120°W、100°W、80°W 为准。无其他实质冲突。
- `verification.status: verified`。
- 评分细则：未找到官方细则；36、39 题逐点分值来自新浪博客解析版与原卷参考答案（二手），标 `found` 并注明二手。

## 版权声明

本目录所存原始网页文本仅用于真题库溯源、核对与学术研究，版权归原作者及原发布站点所有。本库不据此营利，亦不替代原卷使用。
