# -*- coding: utf-8 -*-
"""仅替换 2023湖南卷 指定小问的 rubric 相关行，保留文件其余所有内容原样。"""
import re

PATH = "/workspace/gaokao-geography/data/2023/湖南卷.yaml"
SRC = "二手：二一教育（21cnjy.com）《2023年普通高中学业水平选择性考试(湖南卷)地理（解析版）》第{q}题"

# 每个小问的逐点分值细则原文（来自已归档的 21cnjy 解析版）
RUBRICS = {
    "17(1)": "(1)特点：广东省方言区类型多样且分布不均衡，方言交错分布(1分)；当地粤语主要集中分布在珠江三角洲的平原地区(1分)；闽语主要集中分布在雷州半岛和东南部的沿海地区(1分)；客家语主要分布在东北部(1分)。",
    "17(2)": "(2)讲客家语的主要为北方南迁汉人，迁移定居地大多在自然条件较差、开发较晚的东北部山区(2分)；该区域原居民说粤语，大多选择在自然条件较好的平原地区居住，这些地区得到优先发展，成了城镇(2分)；南迁汉人数量较大，占据面积较广(2分)。",
    "18(1)": "(1)位于维斯瓦河下游，河网水系密集，水量大；建有堤坝，落差较大，河流有一定的水能；位于波德平原，沿河多为农业区，谷物加工的需求大。(每点2分，任答两点得4分)",
    "18(2)": "(2)新型谷物加工方式随着工业革命的进行逐渐出现，加工效率更高(2分)；随着土地资源大规模的开发，耕地面积增多，土地产出增多，小型水磨坊的加工不能满足市场需求(2分)；此外随着土地的开发，河流的水系紊乱，水磨坊的水源供给不足(2分)。",
    "18(3)": "(3)可疏浚河道，完善区域水系，恢复部分水磨坊的功能(2分)；水磨坊属于农业遗产，可适当保留，发展以农业记忆为主题的旅游业(2分)。",
    "19(1)": "(1)(甲河源段为实线，乙河源段为虚线)。(作图2分，图例标注正确2分，共4分)",
    "19(2)": "(2)甲河袭夺乙河。(2分)甲河流经地区的岩石节理发育，成岩作用弱，抗侵蚀能力弱；甲河落差大，流速快，溯源侵蚀能力更强，河源逐渐向分水岭伸展，最终切穿分水岭袭夺乙河。(4分)",
    "19(3)": "(3)可对该活动路径进行导航；对观测点进行实时定位；对河流各测量点进行准确海拔测量；具有授时功能。(每点2分，任答两点得4分)",
    "20(1)": "(1)丙处。(1分)理由：该采矿区成矿物质来源于前寒武纪火成岩，而太古宙属于前寒武纪时期(1分)；丙处位于流经采矿区河流的上游，流水侵蚀、搬运作用强(1分)；从而将含锆重砂矿物运移至矿区沉积下来，形成锆砂矿(1分)。",
    "20(2)": "(2)莫桑比克位于南半球，属于热带草原气候，降水季节差异大(2分)；湿季时雨水对地表侵蚀作用强，河流挟带大量含锆重砂矿物在河口附近堆积(2分)；1～3月属于湿季后期，上游来水量减小，进潮量大，受潮水顶托作用影响的范围广，使湿季积累的含锆重砂矿物在高潮线以上大量富集(2分)。",
    "20(3)": "(3)锆作为一种战略性稀有重金属，主要分布在澳大利亚和非洲，我国锆资源储量少，国内自身供给能力弱；锆主要由澳大利亚、英国、美国供应商开发，我国锆资源开发能力弱，开发经济成本较高；莫桑比克距我国较远，且海运受制于他国，使我国增加锆资源区外调配难度，增大锆资源供应风险。(每点2分，任答两点得4分)",
}

with open(PATH, encoding="utf-8") as f:
    lines = f.read().split("\n")

out = []
current_id = None
replaced = set()
i = 0
# 匹配小问 id 行（缩进 + "- id: \"X(Y)\""）
id_re = re.compile(r'^(\s*)- id:\s*"(1[789]\(\d\)|20\(\d\))"\s*$')
while i < len(lines):
    line = lines[i]
    m = id_re.match(line)
    if m:
        current_id = m.group(2)
    # 当处于目标小问，且遇到 rubric: null 起始的连续4行字段块，替换
    if current_id in RUBRICS and line.strip() == "rubric: null":
        indent = line[:len(line) - len(line.lstrip())]
        # 期望接下来4行依次是 rubric/rubric_source/rubric_status/rubric_note
        block = lines[i:i+4]
        assert block[1].strip().startswith("rubric_source:"), (current_id, block)
        assert block[2].strip().startswith("rubric_status:"), (current_id, block)
        assert block[3].strip().startswith("rubric_note:"), (current_id, block)
        parent_q = current_id.split("(")[0]
        newblock = [
            f"{indent}rubric: |",
            f"{indent}  {RUBRICS[current_id]}",
            f'{indent}rubric_source: "{SRC.format(q=parent_q)}"',
            f"{indent}rubric_status: found",
            f"{indent}rubric_note: 二手逐点分值细则，已据题号与设问核对，非考试院原件。",
        ]
        out.extend(newblock)
        replaced.add(current_id)
        i += 4
        continue
    out.append(line)
    i += 1

assert replaced == set(RUBRICS), (replaced, set(RUBRICS) - replaced)
with open(PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print("已替换小问:", sorted(replaced))
