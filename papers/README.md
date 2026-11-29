# 原始试卷归档

本目录保存每份试卷的**原始来源文件**与**页面图**，与 `data/` 下的结构化 YAML 一一对应。

## 目录约定

```
papers/<年份>/<卷别>/
├── README.md                      # 来源清单、验证记录、版权说明
├── source-<域名>.pdf              # 从来源网站下载的原始 PDF
├── source-<域名>-pages.pdf        # 若来源为图片，按页面顺序合成的 PDF
└── pages/page-01.png ...          # 页面图，供 YAML 中 figures 字段引用
```

命名中的 `<域名>` 取主域名，如 `source-book118.pdf`、`source-gaokao-cn-answers.pdf`。

## 规则

1. **原始文件不得改动**：下载到的 PDF 原样保存，不裁剪、不重排、不压缩内容。
2. 允许另行生成排版版 PDF，但必须保留原始文件，且在 README 中说明差异。
3. 页面图按来源页码顺序命名，YAML 的 `figures[].image` 直接引用。
4. 每份试卷的 `papers/<年份>/<卷别>/README.md` 必须记录：来源标题、域名、URL、抓取日期、用途、比对结果、冲突说明。
5. 双源验证标准见 [docs/VERIFICATION.md](../docs/VERIFICATION.md)。

## 版权

归档文件仅用于教学研究与版本比对，著作权归原命题机构与出版单位所有。权利人提出异议时，将删除对应文件。
