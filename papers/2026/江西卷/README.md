# 2026 江西卷地理 · 证据归档

## 来源表（均已实际访问，2026-11-29）

| 域名 | 标题 | URL | 用途 | 归档文件 |
| --- | --- | --- | --- | --- |
| gaokaozhitongche.com | 2026江西高考(新高考Ⅰ卷)地理试题及参考答案 | https://app.gaokaozhitongche.com/newsexam/pc/aDBvy3VD | 题干、选项、答案 | `sources/gaokaozhitongche.com.txt` |
| mp.weixin.qq.com | 2026年普通高中学业水平选择性考试 江西卷地理 | http://mp.weixin.qq.com/s?__biz=MzA3MjU1ODE5OA==&mid=2657022448&idx=2&sn=62402b18b2cd7488f9913f7266eae34f | 题量、题号、题干、逐题解析 | `sources/mp.weixin.qq.com.txt` |
| yeyulingfeng.com | 2026高考江西卷地理试题解析 | https://www.yeyulingfeng.com/a/1055190.html | 题号冲突记录、答案交叉核对 | `sources/yeyulingfeng.com.txt` |
| book118.com | 2026年江西高考地理试卷试题真题精校打印版.pdf | https://max.book118.com/html/2026/1005/7141004162011156.shtm | 题量冲突记录 | `sources/book118.com.txt` |
| 21cnjy.com | 江西省2026年高考真题地理试卷(试题不全)(网络参考版)(有答案) | https://mip.21cnjy.com/P/26850164.html | 题量与结构核对 | （同域，摘要见 SOURCES.md） |

> 网页正文通过 curl 抓取后以 BeautifulSoup 提取为纯文本落盘；微信页面反爬，正文通过 WebSearch 取得原文摘录后落盘。逐次访问记录见 `sources/SOURCES.md`。

## 比对结论

- **采用的卷面结构**：选择题 15 小题×3=45 分，综合题 16～18 共 55 分，满分 100 分。该结构由 gaokaozhitongche.com、mp.weixin.qq.com 与 21cnjy.com 三方一致支撑。
- **双域名题干核验**：选择题 1～6（西藏仁布县、番茄）与 10～15（堰塞湖、南极探险、风能）的题干、选项，以及综合题 16～18 的材料与设问，在 gaokaozhitongche.com 与 mp.weixin.qq.com 两个域名逐字一致。
- **题量/题号冲突（降级 partial 的主因）**：
  - book118.com 两篇文档与 yeyulingfeng.com 采用“16 小题×3=48 分 + 综合题 17～19”，与本库采用的 15 小题版相差 1 个题号。
  - gaokaozhitongche.com 正文把 10～15 题错排为 7～12（漏排缺失题后未顺延），但其答案段仍用原卷题号 10～15；本库以微信版逐题解析裁定题号。
  - 两派来源都对中间题组缺失无能为力，故保守取有两个不同域名完整题干与答案互证的版本，并标 `partial`。
- **答案**：`1 D、2 C、3 B、4 A、5 D、6 B、7～9 缺、10 D、11 B、12 A、13 A、14 C、15 C`。微信版解析逐题支撑；yeyulingfeng.com 的 16 小题编号答案整体后移一位，内容一致。
- **缺口**：第 7～9 题题干、选项与答案在所有可访问来源中均缺失（gaokaozhitongche.com “7、8、9题暂时缺失”；微信版“7-9 暂无”）。遵循“找不到就留空”，不收录，不声明 `meta.total_score`。
- **分值**：综合题 16～18 各大题与小题分值未在任何来源公布，故 YAML 不填写 score，仅在 section.note 记录原卷标注的“共55分”。
- **评分细则**：未取得官方评分细则原文；16～18 题各小问均为 `rubric_status: not_found`、`rubric: null`。
- **状态**：`verification.status: partial`——题量/题号冲突且第 7～9 题缺失。网络整理版答案中的明显 OCR 错字已订正并在各题 `answer_note` 中说明。

## 图片

堰塞湖河谷剖面图、南极求援路线图、风速与大气密度曲线图、班怒洋古纬度图、斯卡帕湾图、林地占比表均未在来源中取得可归档的独立图片文件，按规程不写 `figures`。

## 版权说明

以上材料均来自公开可访问的网络页面，仅供高考真题整理与教学研究使用，著作权归原权利人所有。若权利人提出异议，本项目将按要求删除相关内容。
