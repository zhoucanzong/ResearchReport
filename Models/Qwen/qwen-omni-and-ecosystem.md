# Qwen多模态模型与生态全景

音频理解、语音交互与多模态生成的区别在于输出目标和反馈时机。转写系统可以等待句子结束后再生成文字，实时对话则要在信息仍不完整时开始理解，并持续生成可播放的声音。本文沿输入表示、任务条件和流式生成比较各代模型，其他技术路线见[Qwen 综述](report.md)。

---

## Part 1：音频模型深度解析

### 1.1 Qwen-Audio（2023年11月）

#### 1.1.1 概述

[Qwen-Audio](https://arxiv.org/abs/2311.07919) 将语音、环境声、音乐和歌曲的多种任务放进同一训练框架。同一段录音可以要求转写内容、判断情绪或描述背景声，音频本身不足以确定期望输出。模型通过任务标签明确监督目标，让多种标注可以共享音频编码器。

**论文信息**：  
- 标题：*Qwen-Audio: Advancing Universal Audio Understanding via Unified Large-Scale Audio-Language Models*  
- arXiv: 2311.07919  
- 发布时间：2023年11月14日  
- 作者：Yunfei Chu, Jin Xu, Xiaohuan Zhou, Qian Yang, Shiliang Zhang, Zhijie Yan, Chang Zhou, Jingren Zhou  
- 机构：Alibaba Group

#### 1.1.2 模型架构

Qwen-Audio采用经典的**编码器-解码器**架构，包含两个核心组件：

**音频编码器**：
- 初始化自 **Whisper-large-v2**（OpenAI的大规模语音识别模型）
- 将音频波形转换为高维特征表示
- 输入：原始音频波形
- 输出：音频特征序列，直接注入LLM的输入序列中

**大语言模型（LLM）**：
- 基于 **Qwen-7B** 初始化
- 32层Transformer解码器
- 隐藏维度：4096
- 总参数量：约7.7B

**音频-文本融合方式**：  
音频编码器的输出特征直接作为前缀token注入LLM的输入序列，模型以自回归方式生成文本输出。训练目标为最大化条件概率：

$$P_θ(x_t | x_{<t}, Encoder_φ(a))$$

其中 θ 为LLM参数，φ 为音频编码器参数。

#### 1.1.3 多任务预训练框架

Qwen-Audio的核心创新在于其**层次化标签多任务训练框架**，通过条件序列标签解决多任务联合训练的干扰问题：

| 标签层级 | 功能 | 示例 |
|---------|------|------|
| Transcription Tag | 区分转写/分析类任务 | `<\|startoftranscripts\|>`, `<\|startofanalysis\|>` |
| Audio Language Tag | 标识音频中的语言 | 8种语言标记 + `<\|unknown\|>` |
| Task Tag | 指定具体任务类别 | `<\|transcribe\|>`, `<\|translate\|>`, `<\|caption\|>`, `<\|analysis\|>`, `<\|question-answer\|>` |
| Text Language Tag | 指定输出文本语言 | 对应各语言标记 |
| Timestamps Tag | 是否预测时间戳 | `<\|timestamps\|>`, `<\|notimestamps\|>` |
| Output Instruction | 细化任务和输出格式 | 具体文本指令 |

**关键技术特色 — SRWT（Speech Recognition with Word-level Timestamps）**：
- 训练模型在识别语音的同时预测每个词的精确时间戳
- 时间戳与转写词交替预测（开始时间在词前，结束时间在词后）
- 实验证明SRWT显著提升了ASR和音频问答等下游任务性能

#### 1.1.4 预训练数据与任务覆盖

| 音频类型 | 任务 | 数据量（小时） |
|---------|------|--------------|
| 语音 | ASR（多语言语音识别） | 30,000 |
| 语音 | S2TT（语音翻译） | 3,700 |
| 语音 | SRWT（词级时间戳识别） | 21,000 |
| 语音 | 方言识别/ASR | 4,000 |
| 语音 | 语言识别（LID） | 11,700 |
| 语音 | 说话人性别/年龄识别 | 9,600 |
| 语音 | 情感识别/关键词检测/意图分类 | <1,000 |
| 自然音 | 音频描述（AAC） | 8,400 |
| 自然音 | 声音事件分类/检测 | 5,400+ |
| 自然音 | 声学场景分类 | <1,000 |
| 音乐/歌曲 | 音乐描述 | 25,000 |
| 音乐/歌曲 | 音乐流派识别 | 9,500 |
| 音乐/歌曲 | 歌手识别/乐器分类/音高分析 | <1,000 |

**总计覆盖超过30种音频任务**，训练数据超过14万小时。

#### 1.1.5 训练策略

| 配置项 | 多任务预训练 | 监督微调 |
|--------|------------|---------|
| 音频编码器初始化 | Whisper-large-v2 | 第一阶段模型 |
| LLM初始化 | Qwen-7B | Qwen-7B |
| 优化器 | AdamW | AdamW |
| 峰值学习率 | 5e-5 | 1e-5 |
| 训练步数 | 500K | 8K |
| Batch Size | 120 | 128 |
| 精度 | bfloat16 | bfloat16 |

**关键训练细节**：
- 预训练阶段：**冻结LLM，仅训练音频编码器**
- 微调阶段：**冻结音频编码器，仅训练LLM**

#### 1.1.6 主要性能

| 任务 | 数据集 | 指标 | Qwen-Audio | 前最佳 |
|------|--------|------|-----------|--------|
| ASR | LibriSpeech test-clean | WER↓ | 2.0% | 2.1% |
| ASR | Aishell1 test | WER↓ | 1.3% | 1.9% |
| S2TT | CoVoST2 en-zh | BLEU↑ | 41.5 | 33.1 |
| AAC | Clotho | SPIDEr↑ | 0.288 | 0.271 |
| ASC | CochlScene | ACC↑ | 79.5% | 66.9% |
| VSC | VocalSound | ACC↑ | 92.9% | 60.4% |
| MNA | NSynth Instrument | ACC↑ | 78.8% | 50.1% |

---

### 1.2 Qwen2-Audio（2024年7月）

#### 1.2.1 概述

Qwen2-Audio是Qwen-Audio的重大升级版本，发布于2024年7月。相比前代，Qwen2-Audio进行了多项关键改进：简化预训练流程、扩大数据规模、引入DPO对齐，并实现了双模式音频交互能力。

**论文信息**：  
- 标题：*Qwen2-Audio Technical Report*  
- arXiv: 2407.10759  
- 发布时间：2024年7月15日  
- 作者：Yunfei Chu, Jin Xu, Qian Yang, Haojie Wei, Xipin Wei, Zhifang Guo, Yichong Leng, Yuanjun Lv, Jinzheng He, Junyang Lin, Chang Zhou, Jingren Zhou  
- 机构：Qwen Team, Alibaba Group  
- 总参数量：**8.2B**

#### 1.2.2 架构改进

**音频编码器升级**：
- 初始化自 **Whisper-large-v3**（相比前代的v2）
- 音频重采样至 **16kHz**
- 特征提取：**128通道梅尔频谱图**（window size=25ms, hop size=10ms）
- 新增**池化层**（stride=2），将音频表示长度减半
- 编码器输出每帧对应约 **40ms** 原始音频

**LLM基座**：仍为 Qwen-7B

#### 1.2.3 训练流程革新

Qwen2-Audio采用**三阶段训练**流程：

**Stage 1：预训练（自然语言提示）**
- 核心改变：**用自然语言提示替代层次化标签**
- 发现：自然语言提示相比标签系统能提供更好的泛化能力和指令跟随能力
- 大幅扩展数据量

**Stage 2：监督微调（SFT）**
- 精心筛选高质量SFT数据
- 严格质量控制流程
- 实现两种无缝集成的交互模式

**Stage 3：DPO（直接偏好优化）**
- 使用人类标注的好/坏回复对进行训练
- 优化模型在事实性和行为规范方面的表现
- 提升指令跟随能力

#### 1.2.4 双模式音频交互

| 模式 | 描述 | 典型场景 |
|------|------|---------|
| **语音聊天（Voice Chat）** | 用户通过语音自由对话，无需文本输入 | 在线实时交互 |
| **音频分析（Audio Analysis）** | 用户提供音频+文本指令进行分析 | 离线音频文件分析 |

**关键特性**：两种模式无需通过系统提示切换，模型能智能理解音频内容并识别其中的语音指令，在包含环境音、多人对话和语音命令的复杂音频中直接响应。

#### 1.2.5 性能对比

| 任务 | 数据集 | Qwen2-Audio | Qwen-Audio | Gemini-1.5-pro |
|------|--------|-------------|-----------|---------------|
| ASR | LibriSpeech test-clean | **1.6%** | 2.0% | - |
| ASR | LibriSpeech test-other | **3.6%** | 4.2% | - |
| ASR | Aishell2 Android | **2.9%** | 3.3% | - |
| S2TT | CoVoST2 en-zh | **45.2** | 41.5 | - |
| S2TT | CoVoST2 zh-en | **24.4** | 15.7 | - |
| VSC | VocalSound | **93.9%** | 92.9% | - |
| AIR-Bench | Speech | **7.18** | 6.47 | 6.97 |
| AIR-Bench | Sound | **6.99** | 6.95 | 5.49 |
| AIR-Bench | Music | **6.79** | 5.52 | 5.06 |
| AIR-Bench | Mixed | **6.77** | 6.08 | 5.27 |

[Qwen2-Audio 表 2 与结果讨论](https://arxiv.org/html/2407.10759v1) 使用 GPT-4 对 AIR-Bench Chat 的回答评分。作者报告 Qwen2-Audio 在语音、声音、音乐和混合音频四类中的均分均高于表内 Gemini-1.5-Pro。后者受安全过滤影响，实际参评样本减少约五分之一。若缺失样本的任务难度与保留样本不同，均分差异也会包含样本选择效应。上表的转写错误率和翻译得分还采用各自的协议，应分别解读。

#### 1.2.6 多语言覆盖

Qwen2-Audio支持的语言包括但不限于：
- 英语、中文（普通话）、粤语
- 法语、德语、西班牙语、意大利语
- 以及Common Voice等数据集覆盖的更多语言

---

### 1.3 多人录音的时间与归属

[Qwen-Audio-3.1-Captioner 精读](papers/2612.14740-qwen-audio-31-captioner.md) 涉及一个与实时交互并行的任务。两个人同时发言时，文字顺序没有唯一答案，输出必须保留重叠区间和不同说话人的归属。模型分窗读取音频，把局部事件放到同一时钟上，再汇总场景。训练时在完整录音上对齐事件，区分转写错误、活动区间遗漏和同时发言的覆盖。讨论长录音时，能否保存说话人身份、能否定位跨窗事件与何时能作出回应是三个不同的评价问题。

## Part 2：Qwen2.5-Omni全模态模型深度解析

### 2.1 概述

Qwen2.5-Omni是Qwen团队于2025年3月发布的**端到端全模态模型**，首次在单一模型中统一了文本、图像、音频和视频的感知能力，并能以流式方式同时生成文本和自然语音响应。

**论文信息**：  
- 标题：*Qwen2.5-Omni Technical Report*  
- arXiv: 2503.20215  
- 发布时间：2025年3月26日  
- 作者：Jin Xu, Zhifang Guo, Jinzheng He, Hangrui Hu, Ting He, Shuai Bai, Keqin Chen, Jialin Wang, Yang Fan, Kai Dang, Bin Zhang, Xiong Wang, Yunfei Chu, Junyang Lin  
- 参数规模：**7B**

### 2.2 Thinker-Talker 架构

Qwen2.5-Omni的核心架构创新是 **Thinker-Talker** 双模块设计，灵感来源于人脑的"思考"与"表达"分离：

#### 2.2.1 Thinker（思考者）

- 功能：如同"大脑"，负责接收和理解多模态输入，生成文本响应
- 本质：一个大型语言模型
- 输入：文本、图像、音频、视频的统一表示
- 输出：文本token + 高维隐藏表示（传递给Talker）

#### 2.2.2 Talker（表达者）

- 功能：负责语音生成
- 架构：**双轨自回归Transformer解码器**（设计灵感源自Mini-Omni）
- 输入：直接使用Thinker输出的隐藏表示
- 输出：音频token序列
- 特点：确保语音生成与文本语义的一致性

#### 2.2.3 端到端设计优势

- Thinker和Talker**联合训练和推理**
- 避免了文本和语音两个模态之间的相互干扰
- 实现了真正的端到端多模态生成

### 2.3 TMRoPE（Time-aligned Multimodal RoPE）

为了同步视频输入和音频的时间戳，Qwen2.5-Omni提出了创新的位置编码方案 **TMRoPE**：

- 全称：Time-aligned Multimodal Rotary Position Embedding
- 核心思想：将音频和视频按照时间顺序**交错排列**
- 确保不同模态的时间信息在位置编码中对齐
- 使模型能够理解多模态信息的时序关系

### 2.4 流式处理架构

#### 2.4.1 块式处理（Block-wise Processing）

- 音频编码器和视觉编码器均采用**块式处理**方式
- 允许模型在接收输入的同时开始处理
- 实现多模态信息的实时流式输入

#### 2.4.2 滑动窗口DiT（Sliding-window DiT）

用于将音频token解码为实际波形：
- 采用**滑动窗口注意力机制**的扩散Transformer（DiT）
- 限制感受野范围
- 目的：**减少首包延迟**（initial package delay）
- 支持流式音频生成

### 2.5 多模态输入处理

| 模态 | 编码器 | 处理方式 |
|------|--------|---------|
| 文本 | 文本编码器（Tokenizer） | 直接编码为token序列 |
| 图像 | Qwen2.5-VL 视觉编码器 | 块式特征提取 |
| 视频 | Qwen2.5-VL 视觉编码器 | 逐帧块式处理 |
| 音频 | 音频编码器（Whisper系列） | 块式频谱特征提取 |

### 2.6 跨模态理解与语音生成的评测

[Qwen2.5-Omni 技术报告](https://arxiv.org/abs/2503.20215) 比较了语音和文字输入下的 MMLU、GSM8K 表现。同一题目用不同形式输入，最终回答接近，说明在这些朗读题中，语音输入能够保留解题所需的主要信息。若题目的答案取决于重音、犹豫或背景声，文字本身就会丢失证据，需要另设保留声学信息的对照。

语音输出还包括音色、节奏与播放连续性。文本答案正确时，合成语音仍可能误读数字或停顿异常。因而评价 Thinker 与 Talker 的分工，需要同时检查答案内容和实际音频，并区分首段播报前的等待与长回答过程中持续生成的速度。

### 2.7 语音生成能力

- 流式自然语音生成
- 鲁棒性和自然度优于大多数现有方案
- 支持实时对话场景
- 通过DiT解码器将离散音频token转换为连续波形

---

## Part 3：专业方向模型概述

### 3.1 Qwen2.5-Coder（代码生成）

#### 基本信息
- 论文：*Qwen2.5-Coder Technical Report* (arXiv: 2409.12186)
- 发布时间：2024年9月
- 前身：CodeQwen1.5
- 模型规模：0.5B / 1.5B / 3B / 7B / 14B / 32B

#### 核心特点
- 基于 Qwen2.5 架构，继续在超过 **5.5万亿token** 的代码语料上预训练
- 通过精细数据清洗、可扩展的合成数据生成、平衡数据混合实现卓越代码能力
- **保留通用语言和数学能力**的同时专精代码
- 许可证：Apache 2.0（大多数尺寸）

#### 从函数生成到代码修复

[Qwen2.5-Coder 技术报告](https://arxiv.org/abs/2409.12186) 涵盖代码生成、补全与修复。HumanEval 和 MBPP 检验生成的函数能否通过给定测试。代码补全还要利用缺失位置两侧的上下文，仓库修复则需先定位错误并检查对其他文件的影响。比较不同模型时，应把单次生成、反复执行测试以及访问仓库工具的设置分开。

---

### 3.2 Qwen2.5-Math（数学推理）

#### 基本信息
- 论文：*Qwen2.5-Math Technical Report: Toward Mathematical Expert Model via Self-Improvement* (arXiv: 2409.12122)
- 发布时间：2024年9月
- 前身：Qwen2-Math
- 模型规模：1.5B / 7B / 72B

#### 核心特点
- 在大规模数学相关数据上预训练，包含 Qwen2-Math 生成的合成数据
- **支持中英双语**数学问题求解
- 支持多种推理方法：
  - **CoT**（Chain-of-Thought）：链式推理
  - **PoT**（Program-of-Thought）：程序化推理
  - **TIR**（Tool-Integrated Reasoning）：工具集成推理

#### 工具调用如何改变结果

工具集成推理把部分计算交给解释器。模型需要先把题意转换为可执行表达式，再将执行结果解释为答案。若表达式本身建立在错误假设上，工具只会准确执行错误的计算。比较纯文本推理和工具推理时，应同时报告工具权限、执行次数与失败后的重试条件。

---

### 3.3 QwQ（推理模型）

#### 基本信息
- 首个预览版：QwQ-32B-Preview（2024年11月）
- 正式版：QwQ-32B（2025年3月）
- 参数量：32B
- 许可证：Apache 2.0

#### 核心理念

QwQ是Qwen系列的**推理专用模型**，通过大规模强化学习（RL）训练，实现深度思考和复杂推理能力。

#### 技术特点
- 基于强大的预训练基础模型 + **规模化强化学习**
- 不同于传统指令微调模型，QwQ能够进行思考和推理
- 集成了**Agent相关能力**：批判性思维 + 工具使用 + 基于环境反馈的推理调整
- 32B参数实现了与 DeepSeek-R1（671B参数，37B激活）相当的性能

#### 性能对比
- 数学推理：与 DeepSeek-R1、o1-mini 竞争
- 代码能力：强大的编程推理
- 通用问题解决：全面的推理能力
- 具体基准包括 AIME、MATH、LiveCodeBench 等

---

### 3.4 视觉定位与音视频问答

Qwen2.5-VL 通过动态分辨率保留不同尺度的图像细节，Qwen3-VL 进一步调整时空位置编码并把多个深度的视觉特征注入语言模型。面向音视频问答，单独识别画面与声音还不够。若多个人轮流讲话，系统需要把被识别的语音片段和相应画面中的人物联系起来。对齐误差可以在转写完全正确的情况下导致说话人归属错误。视觉机制见[视觉语言分册](qwen-vl-models.md)。

## Part 4：从语义回答到连续语音

### 4.1 多码本如何影响串行生成

音频编解码器可用多个离散码本共同描述一个时间帧。逐个生成所有码字会拉长串行路径，完全独立预测又难以利用先前码字已经表达的声学信息。[Qwen3-Omni 技术报告](https://arxiv.org/html/2509.17765v1) 把时间推进与帧内细化分开。Talker 每步推进一个音频帧，多词元预测模块补充该帧的残差码本。这样，大模型跨时间的生成步数与帧数相连，帧内仍需额外计算，并依赖声码器及时将码字还原为波形。

[Qwen3.5-Omni 图 2](https://arxiv.org/html/2604.15804v1) 继续使用 Thinker 和 Talker。Thinker 负责解释输入和组织文字回答，Talker 利用其高层表示流式生成多码本序列。声学输出可以在完整文字回答结束前开始，这有利于缩短等待。另一方面，已经播放的内容难以撤回。实时翻译若在听到从句末尾的否定词前便开始播报，就可能需要显式更正。

### 4.2 怎样区分模型处理速度与用户感知延迟

第一次听到回复之前，系统可能需要积累输入分块、等待可判断的语义前缀、产生首批声学码字并完成解码。各阶段可以重叠，端到端延迟由必须依次完成的操作决定。缩小分块能提前触发编码，也可能增加调度开销，减少可用于判断语义的上下文。

对长音视频，另一类失效来自时间对齐。若把字幕整体平移一小段时间，文字内容保持完整，事件与字幕的对应却被破坏。将内容正确率、事件边界偏差和说话人归属分别报告，有助于定位是识别、同步还是输出组织出了问题。跨系统比较还需统一音频采样率、视频帧率、输入时长和首音测量起点。相关讨论见[实时多模态交互](../../LLM/RealtimeMultimodal/report.md)。

---

## 论文引用列表

### 音频/全模态方向

1. **Qwen-Audio**  
   Chu, Y., Xu, J., Zhou, X., Yang, Q., Zhang, S., Yan, Z., Zhou, C., & Zhou, J. (2023). Qwen-Audio: Advancing Universal Audio Understanding via Unified Large-Scale Audio-Language Models. *arXiv preprint arXiv:2311.07919*.

2. **Qwen2-Audio**  
   Chu, Y., Xu, J., Yang, Q., Wei, H., Wei, X., Guo, Z., Leng, Y., Lv, Y., He, J., Lin, J., Zhou, C., & Zhou, J. (2024). Qwen2-Audio Technical Report. *arXiv preprint arXiv:2407.10759*.

3. **Qwen2.5-Omni**  
   Xu, J., Guo, Z., He, J., Hu, H., He, T., Bai, S., Chen, K., Wang, J., Fan, Y., Dang, K., Zhang, B., Wang, X., Chu, Y., & Lin, J. (2025). Qwen2.5-Omni Technical Report. *arXiv preprint arXiv:2503.20215*.

### 通用/专业方向

4. **Qwen2.5**  
   Qwen Team. (2024). Qwen2.5 Technical Report. *arXiv preprint arXiv:2412.15115*.

5. **Qwen2**  
   Yang, A., Yang, B., Hui, B., Zheng, B., Yu, B., Zhou, C., ... & others. (2024). Qwen2 Technical Report. *arXiv preprint arXiv:2407.10671*.

6. **Qwen2.5-Coder**  
   Hui, B., Yang, J., Cui, Z., Yang, J., Liu, D., Zhang, L., ... & Lin, J. (2024). Qwen2.5-Coder Technical Report. *arXiv preprint arXiv:2409.12186*.

7. **Qwen2.5-Math**  
   Qwen Team. (2024). Qwen2.5-Math Technical Report: Toward Mathematical Expert Model via Self-Improvement. *arXiv preprint arXiv:2409.12122*.

8. **QwQ-32B**  
   Qwen Team. (2025). QwQ-32B: Embracing the Power of Reinforcement Learning. *Qwen Blog*.

9. **Qwen-VL**  
   Bai, J., Bai, S., Yang, S., Wang, S., Tan, S., Wang, P., Lin, J., Zhou, C., & Zhou, J. (2023). Qwen-VL: A Frontier Large Vision-Language Model with Versatile Abilities. *arXiv preprint arXiv:2308.12966*.

### 关键技术依赖

10. **Whisper**  
    Radford, A., Kim, J. W., Xu, T., Brockman, G., McLeavey, C., & Sutskever, I. (2023). Robust Speech Recognition via Large-Scale Weak Supervision. *ICML 2023*.

---

*报告完*

> 2026-10-22局部日期修订来源：[Qwen2-VL公告](https://qwenlm.github.io/blog/qwen2-vl/) 与 [Qwen2.5-VL公告](https://qwenlm.github.io/blog/qwen2.5-vl/)。本轮只核对本分册时间线这两项，不表示音频/Omni主体已经逐事实复核。
