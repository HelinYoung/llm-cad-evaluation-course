# 从读懂榜单到独立评测 CAD 大模型

**[开始第 01 课](lessons/01.md) · [提交作业与查看历史](https://github.com/HelinYoung/llm-cad-evaluation-course/issues/1) · [考核规则](assessment.md) · [实验材料](lab/)**

第一天用 20 分钟。读第一课，遮住解析做自测，再到学习记录回答入门题。前四周无需编程。每周建议分两次学新课、一次做实验、一次闭卷复测。以掌握情况决定进度，可以跨周。

## 八周路线

周次 | 第一课 | 第二课 | 本周交付
---|---|---|---
1 | [01 看懂排行榜的分数](lessons/01.md) | [02 让比较只改变一个变量](lessons/02.md) | 两张读榜卡和实验协议
2 | [03 把主观要求写成评分细则](lessons/03.md) | [04 双盲对比和标注一致性](lessons/04.md) | 十份判分记录和分歧表
3 | [05 从业务任务抽取题库](lessons/05.md) | [06 建立金标和封存测试集](lessons/06.md) | 出题矩阵和金标卡
4 | [07 算对通过率和成本](lessons/07.md) | [08 识别小样本和误放风险](lessons/08.md) | 配对统计与误判分析
5 | [09 用 Python 从原始数据复算](lessons/09.md) | [10 从手动测试到批量调用](lessons/10.md) | 可复跑的脚本和裁判校准表
6 | [11 看懂 STEP、实体和通孔](lessons/11.md) | [12 验证评分器本身](lessons/12.md) | 四个实测件和一个新反例
7 | [13 验证设计意图和参数联动](lessons/13.md) | [14 从工程图到家具案例](lessons/14.md) | 改参表与工程图澄清实验
8 | [15 从错例提出可检验的改进](lessons/15.md) | [16 交付一次独立选型评测](lessons/16.md) | 选型报告与复现演示

## 怎么做实验

在仓库首页点 **Code → Download ZIP**，解压后用浏览器打开 lab/开始学习.html。网页上可改变榜单权重、做五道校准题、查看十道客服题和十二道 CAD 题、录入双系统结果。网页内周计划是简版，课程以本目录为准。网页记录只在本机保存，导出 JSON 备份。需要批改时在学习记录中粘贴必要的脱敏数据或在原对话提交，勾选进度不会自动同步。

第 9 课开始用 Python 3。第 12 课使用 [uv](https://docs.astral.sh/uv/) 与 CadQuery。样件是教学反例，评分器只适用 T05。陌生模型生成的代码请先审阅，再在没有密钥、断网且受限的隔离环境执行。未实测请写待验证。

## 从岗位要求倒推作品集

- [垂类评测](https://www.zhaopin.com/jobdetail/CC453635220J40914027303.htm) 对应第 1–6、15 课。展示可交给别人执行的评分手册、金标与错例。
- [模型评测工程](https://careers.larksuite.com/campus/position/7669710611392416053/detail) 对应第 7–12、16 课。展示自动复测、统计分析与结论。
- [智能评测](https://talent.baidu.com/jobs/detail/SOCIAL/2c5cdcb2-6c43-4f83-9012-a49d29bc6aa2) 对应第 4、10、15 课。展示人机一致性与回归实验。

岗位为课程设计参考，可能下线。课时、分数线和题量是本课程建议。完成模拟练习与有真实模型实测经历应分开表述。

## 延伸阅读

[评测设计与裁判偏差](https://developers.openai.com/api/docs/guides/evaluation-best-practices) · [参数化 CAD 榜](https://cadbench.ai/) · [可执行 CAD 测试](https://github.com/dimitrismallis/CADTestBench) · [多模态重建研究](https://arxiv.org/abs/2605.10873)
