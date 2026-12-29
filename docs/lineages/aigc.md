# 内容生成的技术谱系

[全库发展历程](../lineages.md) · [跨领域学习路线](../learning-paths.md) · [AIGC 板块](../../AIGC/README.md)

[按媒介学习](../aigc-learning-path.md)适合比较图像、视频、音频与三维输出需要保留的结构。本册从历史转折进入，区分生成目标、数据表示、网络架构和条件接口。一个模型可以同时继承这四个维度上不同路线的设计。

## 生成目标、压缩表示与架构如何汇合

图像生成长期存在多种概率建模方式。自回归方法将图像表示排成序列，依次预测后续符号。扩散方法在带噪状态上反复推断更干净的样本。前者要决定如何排列二维内容，后者要决定怎样安排生成轨迹和求解步数。两类方法都能使用 Transformer，因此看到相同的骨干名称，不能推断它们以相同方式生成。

```mermaid
flowchart TD
    A["图像表示"] --> B["离散符号序列"]
    A --> C["空间潜变量"]
    B --> D["自回归预测"]
    C --> E["去噪或学习向量场"]
    E --> F["卷积网络与 Transformer"]
    D --> G["文本、参考图和局部编辑条件"]
    F --> G
    G --> H["生成结果与原约束分别评价"]
```

- **2020–2021 年，训练目标与采样路径逐渐分开。** [DDPM](https://arxiv.org/abs/2006.11239) 学习逐步逆转噪声，DDIM 在相关训练目标下改变采样轨迹。少走几步可以降低生成成本，对细节和稳定性的影响需要另测。[扩散模型](../../AIGC/DiffusionModels/report.md)进一步比较了引导、流匹配和一致性方法各自改变什么。
- **2021–2022 年，压缩改变计算地点。** [潜空间扩散](https://arxiv.org/abs/2112.10752) 先用自编码器压缩图像，去噪网络在更小的空间网格上运行。成本下降的同时，编码与解码的保真度成为上限。判断小字失败时，先看原图只经过编解码后还能保留多少信息。
- **2022–2024 年，骨干与条件融合成为独立选择。** [DiT](https://arxiv.org/abs/2212.09748) 将潜变量分块后送入 Transformer，原始类别条件实验主要回答骨干能否扩展。PixArt 与 MMDiT 进一步研究文本条件如何参与视觉更新。[DiT 主报告](../../AIGC/DiT/report.md)解释为什么给定相同的块数，文本交互方式仍会改变结果。

## 图像控制为何分成生成、编辑和评测

[图像生成](../../AIGC/ImageGeneration/report.md)从整体视觉质量走向可分解的提示遵循问题。[TextDiffuser（2023）](../../AIGC/ImageGeneration/papers/2305.10855-textdiffuser.md) 把文字布局纳入条件，[GenEval](../../AIGC/ImageGeneration/papers/2310.11513-geneval.md) 则用可检查的对象关系检验生成结果。前者改变生成器，后者改变观察错误的方式。检测器无法识别画面中的对象时，评分下降还可能来自测量工具。

[可控生成](../../AIGC/ControllableGen/report.md)把条件拆得更细。ControlNet 与 T2I-Adapter 以额外分支注入边缘、姿态等空间约束，IP-Adapter 通过图像提示传递参考特征。空间结构准确并不意味着主体身份稳定。2026 年的[主体生成研究](../../AIGC/ImageGeneration/papers/2604.00849-disco-subject-generation.md)适合检验姿态变化后是否仍保留主体特征。

[图像编辑](../../AIGC/ImageEditing/report.md)还引入了**保持不变的义务**。SDEdit 用加噪程度调节原图与生成先验的影响，Prompt-to-Prompt 研究词与空间位置的对应，InstructPix2Pix 学习将编辑指令转换成变换。局部修改若连带改变背景，指令遵循和保真度会给出相反判断。[VIF-Bench](../../AIGC/ImageGeneration/papers/2609.37709-vif-bench.md)进一步检验多张参考图的条件发生冲突时，生成器能否遵循指定的优先级。还可对照 [AtelierEval](../../AIGC/ImageGeneration/papers/2605.22645-atelier-eval.md)，区分上游提示编写与下游绘制的贡献。

## 相同机制进入其他媒介以后

| 方向 | 代表转折 | 新增的失败条件 |
| --- | --- | --- |
| [视频生成](../../AIGC/VideoGen/report.md) | 2022 年 Make-A-Video、Imagen Video 探索时间维度建模，后续 CogVideoX、Wan 等把时间压缩与时空注意力结合 | 单帧清晰仍可能发生身份漂移、动作缺失和因果顺序错误 |
| [音频与音乐生成](../../AIGC/AudioGen/report.md) | 从 WaveNet 的逐采样点建模，到神经编解码器上的 MusicGen，与 AudioLDM 的潜空间扩散并行发展 | 编码保真、短时音色和长时结构由不同阶段约束 |
| [三维生成](../../AIGC/3DGen/report.md) | DreamFusion（2022）从多视角图像先验优化单个对象，后续路线采用显式高斯表示或直接学习三维形状分布 | 特定视角观感无法证明背面几何一致，也无法证明网格可编辑 |
| [数字人](../../AIGC/AvatarGen/report.md) | Wav2Lip（2020）聚焦音画对齐，SadTalker、LivePortrait、OmniHuman 等进一步改变表情、姿态与全身驱动方式 | 口型同步、身份保持和肢体自然度可能彼此冲突 |

视频尤其适合观察这些方向如何重新交汇。[Context Forcing](../../AIGC/VideoGen/papers/2602.06028-context-forcing.md) 处理长生成中的历史条件，[Stream4D](../../AIGC/VideoGen/papers/2608.19556-stream4d.md)讨论静态重建指标为何可能奖励少运动。[CodeWorld-Bench 与 Reelvolve](../../AIGC/VideoGen/topics/code-guided-video.md)则把可执行场景置于生成之前。此时画面错误可能来自场景程序、相机遮挡或成片生成，若只看最终视频，很难确定该改动哪一层。

回到[模型系列](models.md)时，可先核对技术报告实际披露的是训练目标、表示、架构中的哪一项。仅有生成样例和操作界面时，保留可观察的能力边界即可。
