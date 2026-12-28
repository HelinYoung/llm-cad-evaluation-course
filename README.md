# 从读懂榜单到独立评测 CAD 大模型

**[开始第 01 课](lessons/01.md)　·　[在线练习](lab/README.md)　·　[考试目录](exams/README.md)　·　[交卷](https://github.com/HelinYoung/llm-cad-evaluation-course/issues/2)**

先学习，再考试。每周从左到右读两课，在 [课后练习区](https://github.com/HelinYoung/llm-cad-evaluation-course/issues/1) 留下作业。学完后打开 A 卷，把答案贴到 [考试答题区](https://github.com/HelinYoung/llm-cad-evaluation-course/issues/2)。答案会作为评论留存。至少隔 7 天再做已达标周的 B 卷。[查看评分办法](assessment.md)

讲义、试卷和答题都可在 GitHub 网页完成。动手运行 Python 和量测 STEP 需要本地工具。定期批改结果在原 Codex 对话查看。

## 八周路线

周次 | 第一课 | 第二课 | 本周交付 | 周测
---|---|---|---|---
1 | [01 看懂排行榜的分数](lessons/01.md) | [02 让比较只改变一个变量](lessons/02.md) | 两张读榜卡和实验协议 | [学完去考试](exams/01A.md)
2 | [03 把主观要求写成评分细则](lessons/03.md) | [04 双盲对比和标注一致性](lessons/04.md) | 十份判分记录和分歧表 | [学完去考试](exams/02A.md)
3 | [05 从业务任务抽取题库](lessons/05.md) | [06 建立金标和封存测试集](lessons/06.md) | 出题矩阵和金标卡 | [学完去考试](exams/03A.md)
4 | [07 算对通过率和成本](lessons/07.md) | [08 识别小样本和误放风险](lessons/08.md) | 配对统计与误判分析 | [学完去考试](exams/04A.md)
5 | [09 用 Python 从原始数据复算](lessons/09.md) | [10 从手动测试到批量调用](lessons/10.md) | 可复跑的脚本和裁判校准表 | [学完去考试](exams/05A.md)
6 | [11 看懂 STEP、实体和通孔](lessons/11.md) | [12 验证评分器本身](lessons/12.md) | 四个实测件和一个新反例 | [学完去考试](exams/06A.md)
7 | [13 验证设计意图和参数联动](lessons/13.md) | [14 从工程图到家具案例](lessons/14.md) | 改参表与工程图澄清实验 | [学完去考试](exams/07A.md)
8 | [15 从错例提出可检验的改进](lessons/15.md) | [16 交付一次独立选型评测](lessons/16.md) | 选型报告与复现演示 | [学完去考试](exams/08A.md)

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
