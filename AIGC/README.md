<div align="center" markdown="1">

# 🎨 AIGC

**9 条** · 从图像生成与编辑读到视频、音频、3D 和数字人。

[← 返回首页](<../README.md>) · [完整索引](<../INDEX.md>) · [发展历程与技术谱系](<../docs/lineages/aigc.md>) · [跨领域学习路线](<../docs/learning-paths.md>) · [AIGC 学习地图](<../docs/aigc-learning-path.md>)

</div>

<!-- SCRIPT:panel-readme START · 由 scripts/library_index.py 生成，勿手改 -->

![Entries](https://img.shields.io/badge/Entries-9-3f51b5?style=flat-square)
![Panel](https://img.shields.io/badge/Panel-AIGC-9e9e9e?style=flat-square)

## 专题内分析

| 所属报告 | 分册入口 |
| --- | --- |
| 图像生成 | [组合性提示与图像生成评测：从单个对象到开放条件](<ImageGeneration/topics/compositionality-and-evaluation.md>) |
| 视频生成 | [代码引导的视频生成如何保留事件顺序与画面细节](<VideoGen/topics/code-guided-video.md>) |

[查看研究专题与分析分册](<../index/by-topic.md>)

## 主报告

| 条目 | 报告 | 规模 |
| :-- | :-- | --: |
| **3D 生成** | [3D 生成研究：表示、监督与几何一致性](<3DGen/report.md>) | 394 行 |
| **音频与音乐生成** | [音频与音乐生成：从压缩表示到可控长序列](<AudioGen/report.md>) | 278 行 |
| **数字人与 Avatar** | [数字人与 Avatar：身份、动作和声音如何合成到同一段视频](<AvatarGen/report.md>) | 195 行 |
| **可控生成** | [可控生成（Controllable Generation）技术研究报告](<ControllableGen/report.md>) | 585 行 |
| **扩散 Transformer（DiT）** | [Diffusion Transformer (DiT) 架构演进研究报告](<DiT/report.md>) | 600 行 |
| **扩散模型** | [扩散模型（Diffusion Models）基础框架与架构演进研究报告](<DiffusionModels/report.md>) | 749 行 |
| **图像编辑与修复** | [图像编辑与修复：让目标变化与原图保留同时成立](<ImageEditing/report.md>) | 432 行 |
| **图像生成** | [图像生成：表示、生成目标、条件控制与评测](<ImageGeneration/report.md>) | 319 行 |
| **视频生成** | [视频生成：从图像先验到时空建模](<VideoGen/report.md>) | 269 行 |

## 📎 子文档

<details markdown="1">
<summary><b>3D 生成</b>（1 份）</summary>

**论文精读**

* [TRELLIS.3：三维生成如何保留可反复修改的几何状态](<3DGen/papers/2612.49085-trellis-3.md>)

</details>

<details markdown="1">
<summary><b>音频与音乐生成</b>（2 份）</summary>

**论文精读**

* [FoleyStream：流式视频拟音中的因果边界与跨块连续性](<AudioGen/papers/2612.12604-foleystream.md>)
* [Tora-live：用接触状态约束流式声画生成的时序](<AudioGen/papers/2612.36346-tora-live.md>)

</details>

<details markdown="1">
<summary><b>数字人与 Avatar</b>（1 份）</summary>

**论文精读**

* [DofiAvatar：流式数字人如何跨片段保持身份与连续动作](<AvatarGen/papers/2612.47762-dofiavatar.md>)

</details>

<details markdown="1">
<summary><b>图像编辑与修复</b>（1 份）</summary>

**论文精读**

* [FlashIn：从真实图像估计适合编辑的初始噪声](<ImageEditing/papers/2612.48538-flashin.md>)

</details>

<details markdown="1">
<summary><b>图像生成</b>（13 份）</summary>

**跨论文综合**

* [组合性提示与图像生成评测：从单个对象到开放条件](<ImageGeneration/topics/compositionality-and-evaluation.md>)

**论文精读**

* [TextDiffuser：先布局，再让扩散模型画字](<ImageGeneration/papers/2305.10855-textdiffuser.md>)
* [T2I-CompBench++：让组合性失败可分项观察](<ImageGeneration/papers/2307.06350-t2i-compbench-plus.md>)
* [GenEval：把文生图对齐拆成可检查的对象条件](<ImageGeneration/papers/2310.11513-geneval.md>)
* [FonTS：把词级字形与参考风格变成两个控制接口](<ImageGeneration/papers/2412.00136-fonts.md>)
* [GenEval 2：基准与判分器都可能随模型进步而漂移](<ImageGeneration/papers/2512.16853-geneval2.md>)
* [SANEval：让开放词汇组合性评测能指出错在哪里](<ImageGeneration/papers/2602.00249-saneval.md>)
* [DisCo：主体身份由参考图决定，文本只描述要改的部分](<ImageGeneration/papers/2604.00849-disco-subject-generation.md>)
* [DynT2I-Eval：动态提示流怎样减少固定题集适应](<ImageGeneration/papers/2605.06170-dynt2i-eval.md>)
* [AtelierEval：把“会写提示”与“会画图”分开评估](<ImageGeneration/papers/2605.22645-atelier-eval.md>)
* [VIF-Bench：多参考图、视觉指令和条件冲突要一起评测](<ImageGeneration/papers/2609.37709-vif-bench.md>)
* [T2ISpec 如何检验图像生成加速对文字、计数和构图的影响](<ImageGeneration/papers/2611.29029-t2ispec.md>)
* [GiR：场景表示的粒度如何影响图像生成](<ImageGeneration/papers/2612.49053-gir.md>)

</details>

<details markdown="1">
<summary><b>视频生成</b>（7 份）</summary>

**跨论文综合**

* [代码引导的视频生成如何保留事件顺序与画面细节](<VideoGen/topics/code-guided-video.md>)

**论文精读**

* [Context Forcing：让长上下文监督跟上自回归学生](<VideoGen/papers/2602.06028-context-forcing.md>)
* [Stream4D：动态几何奖励如何兼顾运动与一致性](<VideoGen/papers/2608.19556-stream4d.md>)
* [Draft Forcing 如何在视频生成中判断哪些片段可以交给小模型](<VideoGen/papers/2611.30328-draft-forcing.md>)
* [ViSPaC：用虚拟地标连接相机位姿和画面运动](<VideoGen/papers/2612.30852-vispac.md>)
* [相机控制信号晚到时，视频模型怎样修正已完成的去噪](<VideoGen/papers/2612.38546-late-camera.md>)
* [CamDoctor：相机运动不足、背景漂移与主体失真的分离诊断](<VideoGen/papers/2612.48447-camdoctor.md>)

</details>

<!-- SCRIPT:panel-readme END -->

---

<sub>本 README 由 `scripts/library_index.py` 自动生成（`scripts/panels.json` 驱动）；详见[完整索引](<../INDEX.md>)与[研究专题](<../index/by-topic.md>)。</sub>
