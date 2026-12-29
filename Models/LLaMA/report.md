---
display_name: LLaMA
---

# LLaMA 系列的技术演进与计算取舍

LLaMA 系列围绕一个持续变化的资源分配问题展开。训练时增加数据量、参数量或监督质量，都可能改善预测。部署时，每个新词元都需要读取模型权重和历史状态，因而两种训练成本相近的方案，可能在长期使用中产生很不相同的推理开销。第一代 LLaMA 以较长时间训练较小模型，Llama 2 和 3 系列逐步压缩注意力缓存，Llama 4 又通过稀疏路由分离模型总容量与单次计算量。

另一条路线改变的是模型获得监督的方式。从对话偏好、代码补全，到视觉条件与教师模型给出的概率分布，同一个语言基座逐渐承担多种任务。两条路线在小模型和多模态长上下文中交汇。前者要用有限容量保留大模型的行为，后者要在同一序列内组织越来越多的文字和视觉信息。

## 1. 概述与时间线

本文按公开技术报告和模型卡追踪基座、代码与视觉分支。前四节分析每一阶段试图解决的问题，第五至七节从数据、缓存、后训练和迁移方式重新比较各代设计，最后讨论哪些结果还需要控制变量才能解释。

| 时间 | 代表模型 | 主要变化 | 适宜比较的变量 |
| --- | --- | --- | --- |
| 2023 年 2 月 | LLaMA 7B 至 65B | 基于公开语料的稠密解码器 | 固定模型规模时延长训练的收益 |
| 2023 年 7 月 | Llama 2 与 Chat | 4K 上下文，大规格采用分组查询注意力，对话偏好学习 | 缓存大小、多轮指令保持 |
| 2023 年 8 月 | Code Llama | 代码继续预训练、填空与长序列训练 | 可见前后文和生成目标 |
| 2024 年 4 月至 7 月 | Llama 3 与 3.1 | 更大词表，8B、70B 到 405B，3.1 扩展到 128K | 输入编码长度、训练阶段与推理预算 |
| 2024 年 9 月至 12 月 | Llama 3.2 与 3.3 | 轻量模型、视觉适配器与更新的 70B 指令模型 | 参数压缩、跨模态接口、后训练差异 |
| 2025 年 4 月 | Llama 4 Scout 与 Maverick | 混合专家、图文早期融合、交错位置编码 | 每词元激活量、总权重与历史长度 |

## 2. 基座模型演进

### 2.1 LLaMA 的训练预算与部署预算

[第一代论文，§§1–2、表 1–2](https://arxiv.org/pdf/2302.13971) 将训练预算与推理预算放在一起考察。若只使用模型少数几次，研究者更关心给定训练成本能取得怎样的损失。若同一个模型要服务大量请求，增加一次性的训练投入，以较小参数量获得可接受的预测能力，就可能降低整个使用周期的开销。作者报告 7B 和 13B 各训练约一万亿词元，33B 与 65B 各约 1.4 万亿词元。数据来自经过处理的网页、代码、百科、书籍、论文和问答资料。

模型在注意力与前馈子层之前使用 RMSNorm，按均方根调整隐藏表示的尺度。前馈层采用 SwiGLU，让一路投影经过非线性激活后调制另一路投影。相对普通两矩阵前馈层，门控引入额外投影，因此论文相应缩小中间维度。旋转位置编码（RoPE）则按位置旋转查询和键，使两者的内积包含相对位置信息。这些设计共同构成了此后多代模型的比较起点。

### 2.2 Llama 2 的上下文扩展与对话适配

[Llama 2 论文，§2、表 1 与附录 A.2](https://arxiv.org/abs/2307.09288) 将上下文长度从 2K 扩展至 4K，训练语料规模增至约两万亿词元。序列增长使每个请求需要保存更多历史键和值。论文中的 34B 与 70B 采用分组查询注意力（GQA），公开发布的 7B、13B、70B 三档中，70B 使用了这一设计。区分论文实验规格与发布规格，可以解释不同材料为何列出不同的模型数量。

对话模型另有一套优化过程。监督微调提供符合指令的示范，帮助性和安全性奖励模型将偏好标注转为候选评分。拒绝采样从同一提示的多条回答中选择示例，近端策略优化（PPO）则利用奖励更新策略。两种方法都受奖励模型区分候选的能力制约。Ghost Attention 在生成多轮训练对话时反复向模型提供初始要求，构造训练样本时再去掉后续重复提示，使模型学习在缺少即时提醒时保持跨轮约束（§3）。

### 2.3 Llama 3 的词表与数据变化

[2024 年 4 月发布说明](https://ai.meta.com/blog/meta-llama-3/)介绍了 8B 和 70B 的 8K 窗口、约 128K 词表和 GQA。词表扩大后，常见字符串可以由更少的词元表达。给定相同的词元预算，模型能处理的原文长度随语言和内容而变化。词表扩大也会增加输入嵌入表和输出分类层的存储。因此，跨代比较预训练词元数时，分词器本身就是解释差异的一项变量。

### 2.4 Llama 3.1 的稠密扩展与长序列训练

[《The Llama 3 Herd of Models》v3，§1、§3](https://arxiv.org/html/2407.21783v3) 将管理大规模开发过程的复杂性列为沿用标准稠密 Transformer 的理由。405B 的意义在于提供一套大规模稠密训练案例。作者在改变模型规模的同时调整了数据筛选、去重和配比，因而跨代分数包含多项干预的共同影响。

3.1 的长上下文训练从较短序列逐级增加长度，最终达到 128K。训练过程中还需跟踪较短任务的表现。位置编码决定模型能够区分怎样的距离，长文档训练则提供利用远程证据的机会。若训练样本即使截去前半段也能准确续写，增加序列长度给远程依赖带来的学习信号仍会很弱。

### 2.5 轻量化与视觉分支

[Llama 3.2 的文本模型卡](https://huggingface.co/meta-llama/Llama-3.2-1B)说明，1B 和 3B 在剪枝后利用 3.1 的 8B、70B 教师输出作为词元级目标。剪枝缩减了学生的计算结构，蒸馏使它在更有限的容量中近似教师的预测分布。同期 11B 与 90B 视觉模型则通过增加图像接口扩展输入类型。[3.3 的 70B 指令模型卡](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct)提供了另一条比较路径，即在相近参数规模下考察后训练版本的任务表现。

### 2.6 Llama 4 的条件计算

[官方模型卡的 Model Information 表](https://huggingface.co/meta-llama/Llama-4-Maverick-17B-128E-Instruct)将两款模型的激活参数均列为 17B。Scout 总参数约 109B，16 个路由专家，标称窗口 10M，训练量约 40T 词元。Maverick 总参数约 400B，128 个路由专家，标称窗口 1M，训练量约 22T 词元。两者在总容量、训练量和上下文上同时存在差异。

在稀疏专家层，每个词元通过共享专家，并由路由器选择一个专门专家。共享路径为所有输入提供共同变换，路由路径允许不同输入调用不同参数。同样采用共享专家的 [DeepSeek-V3](https://arxiv.org/html/2412.19437v2) 每次选择八个路由专家。多选允许组合若干较细的变换，代价是必须合并多个结果。若专家分布在不同设备，跨设备流量还取决于专家放置、词元分布与路由范围，专家个数本身难以预测速度。

## 3. 从视觉适配器到早期融合

[LLaVA](https://arxiv.org/abs/2304.08485) 展示了一种利用现有语言模型的方法。视觉编码器提取图像特征，投影层将特征映射到语言模型的表示空间，视觉指令数据再训练模型根据图像回答问题。视觉连接器与训练样本共同决定语言模型能利用哪些图像信息。

[Llama 3.2 视觉模型](https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/)通过交叉注意力将视觉信息引入原语言主干。文本位置可以向图像特征发出查询，这使新模态的训练能够集中在视觉编码器与适配模块上。冻结原有语言权重可以限制视觉训练对这些参数的直接改写，但图文任务中的注意力分配仍取决于新增模块。

[Llama 4 发布说明](https://ai.meta.com/blog/llama-4-multimodal-intelligence/)将图文联合训练前移到预训练阶段。经过编码的图像和文本进入共同的主干，跨模态关系可以在多层计算中形成。由此出现新的预算分配问题。提高图像分辨率通常会占用更多视觉位置，压缩图像则可能削弱小字或局部关系。要区分融合方式与输入分辨率的贡献，需要控制视觉编码器、视觉词元数和训练数据。

## 4. Code Llama 与生成顺序

[Code Llama 论文，§§2.2–2.4](https://arxiv.org/pdf/2308.12950)从 Llama 2 出发进行代码继续预训练，并区分通用代码、Python 专项和指令跟随等变体。对于函数续写，模型只需根据此前出现的定义预测后文。编辑器中的插入任务通常还给出了后续调用、返回值和已有测试，这些信息能够约束缺失实现。

中间填充（FIM）将原文拆成前缀、缺失片段和后缀，通过重排和特殊标记，使模型在生成缺失片段以前已经看到两侧上下文。它改变训练序列的组织方式，同时保留自回归的词元预测目标。论文中具备填空能力的规格与仅做续写的规格应分别比较，尤其是 34B 未采用该填空目标。

长上下文训练提供了另一项互补能力。作者将训练序列扩展到 16K，并在更长输入上考察外推。低平均困惑度可能来自局部代码结构容易预测，跨文件调用所需的远程定义只占少数位置。评价代码模型时，应把长序列上的整体预测与依赖远处定义的补全任务分开。

## 5. 数据规模与推理成本的联合分析

### 5.1 相同训练成本下的不同部署选择

设两种模型的一次性训练代价分别为 $C_1,C_2$，在给定负载下生成每个词元的平均代价为 $c_1,c_2$，预计总生成量为 $N$。简化的总成本为 $C_i+Nc_i$。若第一种模型训练更贵、推理更省，则当 $N>(C_1-C_2)/(c_2-c_1)$ 时，额外训练投入能够摊回。这一推导假设模型达到相同的任务要求，并以统一单位计算资源成本。

对长文档服务，输入预填充、缓存驻留和输出解码应分别计价。复用前缀、改变并发量或采用稀疏路由都会改变上式中的平均代价。因此从早期小模型的长训练到后来的混合专家，可以看出两种降低重复计算成本的思路，前者压缩每次调用的模型规模，后者保留大容量并按输入选择部分参数。

### 5.2 GQA 如何改变长上下文的内存约束

忽略缓存量化、分页碎片与跨请求共享，一个批次的键值缓存近似为

$$
M_{KV}=2BLT H_{KV}d_h s.
$$

其中 $B$ 是请求数，$L$ 是层数，$T$ 是每个请求的历史长度，$H_{KV}$ 是键值头数，$d_h$ 是头维度，$s$ 是单个元素的字节数。系数 2 对应键和值。若保留 64 个查询头、将键值头从 64 减为 8，其他条件不变时缓存降至原来的八分之一。这个算例说明了 GQA 为增加并发量提供的空间，实际延迟还取决于权重读取与缓存访问各自的占比。

分组共享也会减少键和值的独立投影数量。[GQA 论文](https://arxiv.org/abs/2305.13245)比较了不同分组数下的质量和推理效率。Llama 2 先在较大规格采用该机制，Llama 3 扩大其应用范围。随着序列继续增长，缓存容量与位置外推又成为两项必须同时满足的条件。

### 5.3 位置编码与远程证据

RoPE 通过不同频率的旋转使查询与键的内积反映相对位移。当测试距离超出训练范围时，模型接触到的旋转相位组合会发生变化。改变频率基数或调整位置尺度，能够改变长距离下这些组合的分布。Llama 4 的 iRoPE 将使用旋转编码的注意力层与不使用显式位置编码的层交错，并配合推理时的注意力温度调整。

[Meta 对 Scout 的说明](https://ai.meta.com/blog/llama-4-multimodal-intelligence/)分别给出了 256K 训练长度以及更长输入上的检索与代码负对数似然分析。检索实验检验能否在干扰内容中找回目标片段，代码似然衡量对后续词元的平均预测。跨文档推理还需要合并多处信息。若要判断位置外推是否改善了这类任务，可以固定总长度和证据数量，改变证据距离，再单独改变无关材料的比例。

## 6. 开放权重如何改变迁移研究

Alpaca 以合成指令扩展监督样本，Vicuna 利用对话记录研究多轮交互，WizardLM 通过改写任务提高指令复杂度。相同基座提供了比较数据构造的机会，但训练长度、样本过滤与评审模型常随之改变。仅凭不同系统的最终偏好分数，难以确定哪一种数据来源贡献最大。

[LoRA](https://arxiv.org/abs/2106.09685) 与 [QLoRA](https://arxiv.org/abs/2305.14314)则改变了适配阶段的内存需求。LoRA 把部分权重更新限制在低秩矩阵乘积中，减少可训练参数和优化器状态。QLoRA 进一步量化冻结基座，计算时仍通过这些层传递梯度以更新适配器。这使数据实验可以在较小的内存预算下进行。评价时还应区分基座量化造成的变化和低秩更新带来的变化。

## 7. 后训练与蒸馏中的监督粒度

### 7.1 从奖励筛选到偏好优化

Llama 2 Chat 与 Llama 3 的共同问题是如何使用同一提示下质量不同的候选。使用奖励模型选择较优回答，再把它加入监督集，可以将搜索成本转移到训练时。其局限在于被淘汰回答中的相对信息会丢失，而且筛选器容易反复放大自身偏好的表达方式。

[Llama 3 技术报告 v3，图 7、§4.2](https://arxiv.org/html/2407.21783v3)将候选筛选、监督微调与直接偏好优化（DPO）组织成迭代过程。DPO 利用优选与落选回答相对于参考策略的似然变化，直接调整两者的相对偏好。新策略又改变了下一轮能采集到的回答。论文的工具使用部分还报告，拒绝采样在该组工具基准上没有观察到收益，因此未沿用这一步。有效的候选筛选需要评分器能够辨认任务实际要求的差别。

### 7.2 序列示范与词元级蒸馏

教师生成一条示范时，学生只观察一条实现路径。使用教师的词元分布，则可以保留同一前缀下多个合理后继的相对概率。后者需要取得教师的输出分数，并处理两套词表和输入位置的对应。Llama 3.2 用教师输出恢复剪枝后模型的性能。Llama 4 则把教师监督引入稀疏学生的预训练。

[Meta 的 Behemoth 说明](https://ai.meta.com/blog/llama-4-multimodal-intelligence/)明确记载 Maverick 在预训练中接受 Behemoth 的联合蒸馏，并动态调整硬目标与软目标的权重。硬目标来自实际训练序列，软目标来自教师给出的概率信息。两类目标可在教师偏好与观察到的样本之间形成约束。要估计蒸馏本身的贡献，还需要比较相同学生架构、训练数据与优化预算下的有无教师监督实验。

## 8. 跨代证据与开放问题

LLaMA 的几次转向共同改变了同一项资源约束。更长训练使较小的稠密模型有机会吸收更多样本，GQA 将节省的历史存储空间分配给更长输入或更多请求，稀疏专家则把总容量的增长与每个词元执行的前馈计算部分分离。它们可以组合使用，也可能将主要成本从计算转移到存储、通信或标注。

目前仍有两类归因问题。其一，稠密与稀疏架构的相对优势取决于比较时固定的是训练计算量、总权重内存还是服务延迟。Scout 与 Maverick 在相同激活规模下使用不同总容量，适合说明三个预算能够分离，比较架构效率仍需匹配数据和运行条件。其二，蒸馏能否提高较小模型处理未见任务的能力，取决于学生保留了教师的通用判断还是主要复现了常见示范。分开报告熟悉题型、任务改写和独立采集的新问题，有助于区分这两种解释。

## 9. 参考文献

### 9.1 LLaMA 主线论文与官方博客

1. Touvron, H. et al. *LLaMA: Open and Efficient Foundation Language Models.* arXiv:2302.13971, 2023-02. <https://arxiv.org/abs/2302.13971>
2. Touvron, H. et al. *Llama 2: Open Foundation and Fine-Tuned Chat Models.* arXiv:2307.09288, 2023-07. <https://arxiv.org/abs/2307.09288>
3. Rozière, B. et al. *Code Llama: Open Foundation Models for Code.* arXiv:2308.12950, 2023-08. <https://arxiv.org/abs/2308.12950>
4. Meta AI. *Introducing Meta Llama 3: The most capable openly available LLM to date.* 2024-04. <https://ai.meta.com/blog/meta-llama-3/>
5. Llama Team, Meta AI. *The Llama 3 Herd of Models.* arXiv:2407.21783, 2024-07. <https://arxiv.org/abs/2407.21783>
6. Meta AI. *Introducing Llama 3.1: Our most capable models to date.* 2024-07. <https://ai.meta.com/blog/meta-llama-3-1/>
7. Meta AI. *Llama 3.2: Revolutionizing edge AI and vision with open, customizable models.* 2024-09. <https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/>
8. Meta AI. *Llama 3.3 70B Model Card.* 2024-12. <https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct>
9. Meta AI. *The Llama 4 herd: The beginning of a new era of natively multimodal AI innovation.* 2025-04. <https://ai.meta.com/blog/llama-4-multimodal-intelligence/>
10. Meta AI. *Llama 4 official site.* <https://www.llama.com/models/llama-4/>

### 9.2 关键基础技术

11. Su, J. et al. *RoFormer: Enhanced Transformer with Rotary Position Embedding.* arXiv:2104.09864, 2021.
12. Shazeer, N. *GLU Variants Improve Transformer.* arXiv:2002.05202, 2020. （SwiGLU）
13. Zhang, B., Sennrich, R. *Root Mean Square Layer Normalization.* NeurIPS, 2019. （RMSNorm）
14. Ainslie, J. et al. *GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints.* arXiv:2305.13245, 2023.
15. Hu, E. et al. *LoRA: Low-Rank Adaptation of Large Language Models.* arXiv:2106.09685, 2021.
16. Dettmers, T. et al. *QLoRA: Efficient Finetuning of Quantized LLMs.* arXiv:2305.14314, 2023.
17. Rafailov, R. et al. *Direct Preference Optimization.* arXiv:2305.18290, 2023.（DPO）

### 9.3 LLaMA 衍生与生态

18. Taori, R. et al. *Stanford Alpaca: An Instruction-following LLaMA model.* 2023.
19. Chiang, W.-L. et al. *Vicuna: An Open-Source Chatbot Impressing GPT-4 with 90% ChatGPT Quality.* LMSYS Org, 2023-03. <https://lmsys.org/blog/2023-03-30-vicuna/>
20. Liu, H. et al. *Visual Instruction Tuning (LLaVA).* NeurIPS, 2023.
21. Zhang, R. et al. *LLaMA-Adapter / LLaMA-Adapter V2.* arXiv:2303.16199, 2023.
22. Xu, C. et al. *WizardLM: Empowering Large Language Models to Follow Complex Instructions.* arXiv:2304.12244, 2023.

### 9.4 综述与第三方分析

23. Abdulla, A. A. et al. *Evolution of Meta's LLaMA Models and Parameter-Efficient Fine-Tuning of Large Language Models: A Survey.* arXiv:2510.12178, 2025-10. <https://arxiv.org/abs/2510.12178>
24. Wolfe, C. *Llama 4: The Challenges of Creating a Frontier-Level LLM.* Substack, 2025. <https://cameronrwolfe.substack.com/p/llama-4>
25. Wolfe, C. *Beyond LLaMA: The Power of Open LLMs.* Substack, 2023.
26. Hugging Face. *Welcome Llama 4 Maverick & Scout on Hugging Face.* 2025-04. <https://huggingface.co/blog/llama4-release>
27. Hugging Face. *Llama 3.1 - 405B, 70B & 8B with multilinguality and long context.* 2024-07. <https://huggingface.co/blog/llama31>
28. Devopedia. *Llama (LLM).* <https://devopedia.org/llama-llm>
29. Wikipedia. *Llama (language model).* <https://en.wikipedia.org/wiki/Llama_(language_model)>
30. Linsight. *Llama 3.1 预训练 / post-training 要点一览.* <https://saicat.github.io/7d7294cb.html>

### 9.5 对比模型（用于跨厂商参照）

31. DeepSeek-AI. *DeepSeek-V3 Technical Report.* arXiv:2412.19437, 2024-12.
32. DeepSeek-AI. *DeepSeek-R1.* 2025.
33. Mistral AI. *Mixtral of Experts.* arXiv:2401.04088, 2024.
34. Qwen Team. *Qwen2 / Qwen2.5 / Qwen3 Technical Reports.* 2024-2025.
