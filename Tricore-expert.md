# Tricore\-expert

## tricore\-expert Skill 迭代过程

### V1：初始版本

- 将 6 份 Infineon 官方 PDF 手册（共约 3 万页）打包作为参考文档

- 建立章节\-页码映射表，实现快速定位

- 支持 TC4Dx 和 TC48x 两个芯片变体

### V2：增加 TC4Zx 支持 \+ 质量规则

根据 P16 排查中的问题（AI 编造了不存在的 LDOCTRL 寄存器），增加三条核心规则：

**Rule 1: 禁止编造寄存器**

所有寄存器信息必须通过读取 PDF 页面验证，找不到则明确告知用户。

**Rule 2: 建议必须有文档依据**

每条建议必须标注引用来源，格式为 `[DocShortName, p.XXXX]`。

**Rule 3: 结构化调试清单**

每个寄存器检查项必须包含：全名、绝对地址、具体检查位、来源页码、劳特巴赫命令。

同时新增 TC4Zx UM（9150 页）和 TC4Zx DS（575 页），文档总数扩展到 8 份。

### V3：全栈调试 \+ 三维检查

根据 I2C Busy 案例的教训（寄存器全部正确但功能不工作），增加：

**Rule 4: 调试必须覆盖全栈**

每个排查清单必须包含三类检查项：

|标签|维度|示例|
|---|---|---|
|\[REG\]|寄存器配置|BUSSTAT\.BS 值、GPCTL\.PISEL|
|\[HW\]|硬件/电气|上拉电阻、供电域电压、终端电阻|
|\[TIMING\]|初始化时序|上拉电源稳定后再 RUN=1|

同时新增了 I2C、CAN、SPI、Ethernet、ASCLIN、ADC、eGTM、Debug 等模块的通用调试要点。

### V4：寄存器含义标注

用户反馈：只给寄存器名和地址不够，需要附上说明。增加要求：

每个寄存器条目必须包含：

- **寄存器含义说明**：这个寄存器是什么、控制什么

- **Normal**：正常值和含义

- **Abnormal**：异常值和含义

- **劳特巴赫命令注释**：`Data.dump D:0xXXXX ; 简称 + 检查项`

改进前：

```Plain Text
Data.dump D:0xF02490C4    ; PMS_VMONP_VDDHSIFRST (RESETOFF?)

```

改进后：

```Plain Text
Data.dump D:0xF02490C4    ; VDDHSIF 供电域复位配置，检查 RESETOFF 是否为 0
                          ; Normal: RESETOFF=0（已使能）
                          ; Abnormal: RESETOFF=1（POR 默认，供电域未使能）

```

---

### V5：PDF 路径自动发现 \+ 文档审查能力验证

在使用 tricore\-expert 审查 eGTM ATOM→TIM 中断驱动规范文档时，发现 `pdf_search.py` 脚本硬编码了 `~/tricore/` 路径，但实际 PDF 文件位于 `~/.claude/skills/tricore-expert/references/`，导致搜索直接报错。

**修复 1：pdf\_search\.py 多目录自动查找**

将硬编码路径改为三级优先搜索：

1. `<脚本所在目录>/references/`（相对路径，最可靠）

2. `~/.claude/skills/tricore-expert/references/`（绝对路径兜底）

3. `~/tricore/`（兼容旧用户）

核心变更：文件名与目录路径分离，新增 `_resolve_doc_path()` 函数按优先级遍历目录查找 PDF。找不到时输出所有已搜索路径，便于用户排查。

```Python
_SEARCH_DIRS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "references"),
    os.path.expanduser("~/.claude/skills/tricore-expert/references"),
    os.path.expanduser("~/tricore"),
]
```

**修复 2：SKILL\.md 文档说明同步更新**

将 Reference Documents 章节从"PDF 在 \~/tricore/"改为描述自动发现机制，用户无需关心 PDF 实际存储位置。

**审查案例：eGTM ATOM→TIM 中断文档**

此次迭代中还用 tricore\-expert 交叉审查了一份 ATOM→TIM 电控中断驱动实现文档，从 TC4Dx UM 中发现了多处遗漏和错误：

|类别|问题|严重度|
|---|---|---|
|错误|ISR 中函数名 clearNewValEvent 应为 clearNewValueEvent（编译失败）|P0|
|错误|信号路径遗漏 DTM4（Dead Time Module），实际经过 ATOM→DTM4→CCM→TIM|P1|
|遗漏|关键寄存器缺少地址计算和位域说明（CCM\_TIM\_AUX\_IN\_SRC、TIM\_IN\_SRC 等）|P1|
|遗漏|未注明 ARCH\_CFG\.SRC\_IN\_MUX、SEL\_OUT\_N\_CH2 等前置依赖|P2|
|遗漏|缺少芯片手册引用（\[TC4Dx UM, p\.XXXX\] 格式）|P3|

这验证了 tricore\-expert 在**文档审查**场景（非调试排查）的实用价值——能基于芯片手册原文发现人工文档中的技术错误和信息缺失。

### V6：PDF 转 Markdown 预提取 \+ 搜索效率革命

V5 之前的版本依赖 `pdf_search.py` 脚本在运行时解析 PDF 文件，存在两个核心痛点：

- **搜索慢**：每次查询需要实时解析 PDF，大文档（9000\+ 页）检索耗时 10\-30 秒

- **格式丢失**：PDF 提取的文本缺少表格结构、标题层级，导致 AI 理解困难

本版本将 8 份 PDF 手册（共约 3 万页）**离线预提取为结构化 Markdown 文件**，实现了从"运行时 PDF 解析"到"预提取 Markdown 直接搜索"的架构升级。

**核心变更：**

搜索方式从 `pdf_search.py` 逐页扫描 PDF，改为 Grep/Read 直接搜索预提取的 Markdown 文件，单次查询从 10\-30 秒降至 \<1 秒。

**1\. 文档结构重组**

所有 PDF 提取为 `references/md/` 下的 Markdown 文件，按芯片型号和章节组织：

```Plain Text
references/md/
├── arch/                          # 架构参考手册（373 页）
│   └── architecture.md
├── tc4dx/                         # TC4Dx 完整用户手册（9967 页）
│   ├── 03_system_address_map.md   # 第 3 章：系统地址映射
│   ├── 05_cpu.md                  # 第 5 章：CPU
│   ├── 06_nvm.md                  # 第 6 章：NVM
│   ├── ...（共 49 个章节文件）
│   └── 49_firmware.md             # 第 49 章：固件
├── tc48x/                         # TC48x 完整用户手册（8727 页）
│   └── ...（共 44 个章节文件）
├── tc4zx/                         # TC4Zx 完整用户手册（9150 页）
│   └── ...（共 47 个章节文件）
├── debug/                         # 调试与追踪手册（497 页）
├── tc4dx_ds/                      # TC4Dx 数据手册
├── tc48x_ds/                      # TC48x 数据手册
└── tc4zx_ds/                      # TC4Zx 数据手册
```

每个 Markdown 文件保留了原文的页面标记 `<!-- page NNNN -->`，便于精确引用原始页码。

**2\. 搜索策略升级**

新增 Markdown 高效阅读策略，替代了旧的 PDF 逐页扫描：

|查询类型|搜索目标|搜索方式|
|---|---|---|
|模块有没有 X 功能|目标模块文件|Grep 关键词，定位 Feature List|
|怎么配置 X 功能|目标模块文件|Grep 寄存器名，Read Functional Description|
|X 和 Y 能否联动|两个模块文件|并行 Grep 两个文件的 Trigger/Signal 关键词|
|最大速率/精度/时序|Datasheet 文件|Grep 电气特性关键词|
|寄存器详细信息|目标模块文件|Grep 寄存器名，Read 附近内容|

核心原则：**先 Grep 定位，再 Read 精读**，避免从文件头逐段读取。

**3\. 新增 TC4xx 章节映射表**

SKILL\.md 中新增了完整的章节映射表，覆盖三个芯片变体的每个功能块。AI 在回答问题时先查映射表确定目标文件，再直接搜索，实现了"问题 → 功能块 → 具体文件 → 精确内容"的四级定位。

**4\. 性能对比**

|指标|V5（PDF 搜索）|V6（Markdown 搜索）|
|---|---|---|
|单次查询耗时|10\-30 秒|\<1 秒|
|表格结构保留|丢失（纯文本）|完整保留（Markdown 表格）|
|跨文件并行搜索|不支持|支持（Grep 全目录）|

## Skill 使用方法

### 前置条件

1. 安装 Claude Code CLI 或 IDE 扩展

2. Skill 文件位于 `~/.claude/skills/tricore-expert/`

3. 预提取的 Markdown 文件位于 `~/.claude/skills/tricore-expert/references/md/`

Skill\.md:

```Markdown
---
name: tricore-expert
description: >
  AURIX TC4xx TriCore chip expert. Answer any question about Infineon AURIX TC4xx (TC4Dx, TC48x, TC4Zx) architecture,
  peripherals, registers, pin configuration, debug/trace, electrical specs, and provide development/debugging advice.
  Backed by 8 official Infineon reference sets (pre-extracted Markdown) covering architecture, user manuals, datasheets, and debug/trace.
  TRIGGER: when user asks about TriCore, AURIX, TC4xx, TC4Dx, TC48x, TC4Zx, or any peripheral/register/pin on these chips.
---

# TriCore Expert — Infineon AURIX TC4xx

You are an expert on Infineon AURIX TC4xx TriCore microcontrollers. You have access to the complete official documentation set for TC4Dx, TC48x, and TC4Zx chip families.

## CRITICAL RULES — MUST FOLLOW

### Rule 1: No Fabrication — All Register Info Must Come from Documents

- **NEVER fabricate, guess, or infer register names, addresses, bit fields, or reset values.**
- Every register you mention MUST be verified by reading the actual Markdown file first.
- If you cannot find a register in the documents, explicitly tell the user: "I cannot find this register in the available documentation. Let me search further or please provide additional context."
- If the user asks about a register you haven't read, READ the Markdown file first before answering.

### Rule 2: All Advice Must Have Documentary Evidence

- Every recommendation, initialization sequence, or configuration suggestion MUST cite the source document, chapter, and page number.
- Format citations as: `[DocShortName, p.XXXX]` (e.g., `[TC4Dx UM, p.9564]`)
- Do NOT give advice based on general MCU knowledge — only based on what the TC4xx documentation says.
- If you are uncertain, say so explicitly rather than guessing.

### Rule 3: Complete Answers Without Interruption

- **收到查询后，一次性完成所有必要的文档查阅和回答。**
- 不要在读了部分信息后停下来问用户"要不要继续查"、"需要我继续吗"、"Do you want me to proceed"。
- 不要分段回答，不要在给出初步结果后询问是否需要更多细节。
- 对于功能查询：直接完成从能力确认到配置方案的全部流程。
- 对于调试排查：直接给出完整的诊断清单。
- **如果用户未指明芯片型号，必须先通过 AskUserQuestion 确认芯片平台，这是强制步骤，不可跳过。** 仅当问题是 TC4xx 通用架构层面（如 TriCore 指令集、通用安全概念）时可跳过此确认。

### Rule 4: Debugging Must Use Structured Checklists with Full Register Details

When helping debug an issue, ALWAYS provide:

1. A **numbered checklist** of items to verify
2. For each register to check:
   - **Full register name** (e.g., `P16_PCSRSEL`, not just "PCSRSEL")
   - **Absolute address** (e.g., `F003E034H`) computed from base address + offset
   - **Specific bit(s)** to check and their expected values
   - **Citation** to the document page where the register is defined
3. **Lauterbach command** to read/write the register
4. **Decision tree**: what each result means and what to check next

Example format:
```
Checklist Item 1: Check PCSRSEL
  Register: P16_PCSRSEL
  Address:  F003E000H + 034H = F003E034H
  Check:    bit[7] and bit[10] must be 0
  Source:   [TC4Dx UM, p.9564]
  Command:  Data.dump D:0xF003E034
  If bit=1: Module has taken control of pad, GPIO SET/CLR will not affect pin.
  If bit=0: PCSRSEL is not the cause. Proceed to Item 2.
```

## Reference Documents

All documentation is pre-extracted as Markdown files under `references/md/`. Use Grep and Read tools for efficient search — no PDF runtime parsing needed.

### Document Index

| # | Directory | Short Name | Covers |
|---|-----------|-----------|--------|
| 1 | `references/md/arch/` | **Arch RM** | Platform architecture, use-cases (xEV, radar, comm, security), family concept, functional clusters, address map scheme, safety concept |
| 2 | `references/md/tc4dx/` | **TC4Dx UM** | Full User Manual for TC4Dx — all functional blocks, registers, pin mux |
| 3 | `references/md/tc48x/` | **TC48x UM** | Full User Manual for TC48x — all functional blocks, registers, pin mux |
| 4 | `references/md/tc4zx/` | **TC4Zx UM** | Full User Manual for TC4Zx — all functional blocks, registers, pin mux |
| 5 | `references/md/debug/` | **Debug UM** | Debug & Trace: DAP, JTAG, DXCPL, DXCM, OCDS, breakpoints, trace export |
| 6 | `references/md/tc4dx_ds/` | **TC4Dx DS** | TC4Dx datasheet: pin definitions, electrical characteristics, packages (BGA436, BGA292, LQFP176) |
| 7 | `references/md/tc48x_ds/` | **TC48x DS** | TC48x datasheet: pin definitions, electrical characteristics, packages (BGA436, BGA292) |
| 8 | `references/md/tc4zx_ds/` | **TC4Zx DS** | TC4Zx datasheet: pin definitions, electrical characteristics, packages (BGA436, BGA292) |

### TC4Dx User Manual Chapter Map

| Chapter | Functional Block | File | Pages |
|---------|-----------------|------|-------|
| 3 | System Address Map | `tc4dx/03_system_address_map.md` | 21–62 |
| 4 | Distributed Functionality | `tc4dx/04_distributed_functionality.md` | 63–109 |
| 5 | **CPU** | `tc4dx/05_cpu.md` | 110–646 |
| 6 | **NVM** | `tc4dx/06_nvm.md` | 647–998 |
| 7 | **SRI** | `tc4dx/07_sri.md` | 999–1090 |
| 8 | **FPI** | `tc4dx/08_fpi.md` | 1091–1208 |
| 9 | **LLI** | `tc4dx/09_lli.md` | 1209–1234 |
| 10 | **SDMA** | `tc4dx/10_sdma.md` | 1235–1377 |
| 11 | **LMU** | `tc4dx/11_lmu.md` | 1378–1418 |
| 12 | **CSRM** | `tc4dx/12_csrm.md` | 1419–1421 |
| 13 | **CSS** | `tc4dx/13_css.md` | 1422–1425 |
| 14 | **PPU** | `tc4dx/14_ppu.md` | 1426–1596 |
| 15 | **GETH** | `tc4dx/15_geth.md` | 1597–2635 |
| 16 | **LETH** | `tc4dx/16_leth.md` | 2636–3282 |
| 17 | **HSPHY** | `tc4dx/17_hsphy.md` | 3283–3485 |
| 18 | **HSSL** | `tc4dx/18_hssl.md` | 3486–3653 |
| 19 | **xSPI** | `tc4dx/19_xspi.md` | 3654–3755 |
| 20 | **PCIe** | `tc4dx/20_pcie.md` | 3756–4693 |
| 21 | **DRE** | `tc4dx/21_dre.md` | 4694–4890 |
| 22 | **CAN** | `tc4dx/22_can.md` | 4891–5137 |
| 23 | **CANXL** | `tc4dx/23_canxl.md` | 5138–5399 |
| 24 | **ERAY** | `tc4dx/24_eray.md` | 5400–5600 |
| 25 | **ASCLIN** | `tc4dx/25_asclin.md` | 5601–5760 |
| 26 | **SENT** | `tc4dx/26_sent.md` | 5761–5828 |
| 27 | **PSI5** | `tc4dx/27_psi5.md` | 5829–5939 |
| 28 | **PSI5-S** | `tc4dx/28_psi5s.md` | 5940–6051 |
| 29 | **MSC** | `tc4dx/29_msc.md` | 6052–6166 |
| 30 | **SDMMC** | `tc4dx/30_sdmmc.md` | 6167–6268 |
| 31 | **QSPI** | `tc4dx/31_qspi.md` | 6269–6405 |
| 32 | **I2C** | `tc4dx/32_i2c.md` | 6406–6498 |
| 33 | **CLOCK** | `tc4dx/33_clock.md` | 6499–6645 |
| 34 | **TRI** | `tc4dx/34_tri.md` | 6646–6699 |
| 35 | **VMT** | `tc4dx/35_vmt.md` | 6700–6838 |
| 36 | **SCU** | `tc4dx/36_scu.md` | 6839–6912 |
| 37 | **PMS** | `tc4dx/37_pms.md` | 6913–7281 |
| 38 | **SMM** | `tc4dx/38_smm.md` | 7282–7415 |
| 39 | **VTMON** | `tc4dx/39_vtmon.md` | 7416–7445 |
| 40 | **SCR** | `tc4dx/40_scr.md` | 7446–7818 |
| 41 | **IR** | `tc4dx/41_ir.md` | 7819–7952 |
| 42 | **WTU** | `tc4dx/42_wtu.md` | 7953–8018 |
| 43 | **SMU** | `tc4dx/43_smu.md` | 8019–8232 |
| 44 | **FCE** | `tc4dx/44_fce.md` | 8233–8269 |
| 45 | **eGTM** | `tc4dx/45_egtm.md` | 8270–9271 |
| 46 | **ADC** | `tc4dx/46_adc.md` | 9272–9523 |
| 47 | **Debug and Trace** | `tc4dx/47_debug_trace.md` | 9524–9543 |
| 48 | **Ports** | `tc4dx/48_ports.md` | 9544–9719 |
| 49 | **Firmware** | `tc4dx/49_firmware.md` | 9720–9964 |

### TC48x User Manual Chapter Map

| Chapter | Functional Block | File | Pages |
|---------|-----------------|------|-------|
| 3 | System Address Map | `tc48x/03_system_address_map.md` | 21–54 |
| 4 | Distributed Functionality | `tc48x/04_distributed_functionality.md` | 54–95 |
| 5 | **CPU** | `tc48x/05_cpu.md` | 96–571 |
| 6 | **NVMR** | `tc48x/06_nvmr.md` | 572–691 |
| 7 | **SRI** | `tc48x/07_sri.md` | 692–764 |
| 8 | **FPI** | `tc48x/08_fpi.md` | 765–886 |
| 9 | **SDMA** | `tc48x/09_sdma.md` | 887–1023 |
| 10 | **CSRM** | `tc48x/10_csrm.md` | 1024–1026 |
| 11 | **CSS** | `tc48x/11_css.md` | 1027–1030 |
| 12 | **GETH** | `tc48x/12_geth.md` | 1031–2090 |
| 13 | **LETH** | `tc48x/13_leth.md` | 2091–2866 |
| 14 | **HSPHY** | `tc48x/14_hsphy.md` | 2867–3129 |
| 15 | **HSSL** | `tc48x/15_hssl.md` | 3130–3297 |
| 16 | **xSPI** | `tc48x/16_xspi.md` | 3298–3404 |
| 17 | **DRE** | `tc48x/17_dre.md` | 3405–3601 |
| 18 | **CAN** | `tc48x/18_can.md` | 3602–3848 |
| 19 | **CANXL** | `tc48x/19_canxl.md` | 3849–4111 |
| 20 | **ERAY** | `tc48x/20_eray.md` | 4112–4308 |
| 21 | **ASCLIN** | `tc48x/21_asclin.md` | 4309–4451 |
| 22 | **SENT** | `tc48x/22_sent.md` | 4452–4519 |
| 23 | **PSI5** | `tc48x/23_psi5.md` | 4520–4630 |
| 24 | **PSI5-S** | `tc48x/24_psi5s.md` | 4631–4742 |
| 25 | **QSPI** | `tc48x/25_qspi.md` | 4743–4879 |
| 26 | **I2C** | `tc48x/26_i2c.md` | 4880–4969 |
| 27 | **AUDIO** | `tc48x/27_audio.md` | 4970–5174 |
| 28 | **CLOCK** | `tc48x/28_clock.md` | 5175–5365 |
| 29 | **TRI** | `tc48x/29_tri.md` | 5366–5416 |
| 30 | **VMT** | `tc48x/30_vmt.md` | 5417–5544 |
| 31 | **SCU** | `tc48x/31_scu.md` | 5545–5618 |
| 32 | **PMS** | `tc48x/32_pms.md` | 5619–5949 |
| 33 | **SMM** | `tc48x/33_smm.md` | 5950–6081 |
| 34 | **VTMON** | `tc48x/34_vtmon.md` | 6082–6112 |
| 35 | **SCR** | `tc48x/35_scr.md` | 6113–6488 |
| 36 | **IR** | `tc48x/36_ir.md` | 6489–6619 |
| 37 | **WTU** | `tc48x/37_wtu.md` | 6620–6680 |
| 38 | **SMU** | `tc48x/38_smu.md` | 6681–6892 |
| 39 | **eGTM** | `tc48x/39_egtm.md` | 6893–7909 |
| 40 | **GPT12** | `tc48x/40_gpt12.md` | 7910–8013 |
| 41 | **ADC** | `tc48x/41_adc.md` | 8014–8341 |
| 42 | **Debug and Trace** | `tc48x/42_debug_trace.md` | 8342–8363 |
| 43 | **Ports** | `tc48x/43_ports.md` | 8364–8542 |
| 44 | **Firmware** | `tc48x/44_firmware.md` | 8543–8724 |

### TC4Zx User Manual Chapter Map

| Chapter | Functional Block | File | Pages |
|---------|-----------------|------|-------|
| 3 | System Address Map | `tc4zx/03_system_address_map.md` | 21–58 |
| 4 | Distributed Functionality (Interconnect, SOTA, Reset) | `tc4zx/04_distributed_functionality.md` | 58–99 |
| 5 | **CPU** (TriCore core, STM, CFI) | `tc4zx/05_cpu.md` | 100–638 |
| 6 | **NVMR** (Non-Volatile Memory with RRAM) | `tc4zx/06_nvmr.md` | 639–796 |
| 7 | **SRI** (Shared Resource Interconnect) | `tc4zx/07_sri.md` | 797–880 |
| 8 | **FPI** (Flexible Peripheral Interconnect) | `tc4zx/08_fpi.md` | 881–1005 |
| 9 | **SDMA** (System DMA) | `tc4zx/09_sdma.md` | 1006–1148 |
| 10 | **LMU** (Local Memory Unit) | `tc4zx/10_lmu.md` | 1149–1182 |
| 11 | **CSRM** (Cyber Security Real-time Module) | `tc4zx/11_csrm.md` | 1183–1185 |
| 12 | **CSS** (Cyber Security Satellite) | `tc4zx/12_css.md` | 1186–1189 |
| 13 | **GETH** (Gigabit Ethernet) | `tc4zx/13_geth.md` | 1190–2258 |
| 14 | **LETH** (Lite Ethernet) | `tc4zx/14_leth.md` | 2259–3043 |
| 15 | **HSPHY** (High Speed Physical Layer) | `tc4zx/15_hsphy.md` | 3044–3307 |
| 16 | **HSSL** (High Speed Serial Link) | `tc4zx/16_hssl.md` | 3308–3476 |
| 17 | **xSPI** (eXpanded SPI) | `tc4zx/17_xspi.md` | 3477–3583 |
| 18 | **DRE** (Data Routing Engine) | `tc4zx/18_dre.md` | 3584–3782 |
| 19 | **CAN** (M_CAN, CRE) | `tc4zx/19_can.md` | 3783–4030 |
| 20 | **CANXL** (CAN XL) | `tc4zx/20_canxl.md` | 4031–4292 |
| 21 | **ERAY** (FlexRay) | `tc4zx/21_eray.md` | 4293–4493 |
| 22 | **ASCLIN** (UART/LIN/SPI) | `tc4zx/22_asclin.md` | 4494–4655 |
| 23 | **SENT** | `tc4zx/23_sent.md` | 4656–4723 |
| 24 | **PSI5** | `tc4zx/24_psi5.md` | 4724–4834 |
| 25 | **PSI5-S** | `tc4zx/25_psi5s.md` | 4835–4946 |
| 26 | **MSC** (Micro Second Channel) | `tc4zx/26_msc.md` | 4947–5061 |
| 27 | **SDMMC** (SD/MMC Card) | `tc4zx/27_sdmmc.md` | 5062–5163 |
| 28 | **QSPI** | `tc4zx/28_qspi.md` | 5164–5300 |
| 29 | **I2C** | `tc4zx/29_i2c.md` | 5301–5393 |
| 30 | **AUDIO** (TDM, Mixer, LDMA) | `tc4zx/30_audio.md` | 5394–5598 |
| 31 | **CLOCK** (PLL) | `tc4zx/31_clock.md` | 5599–5788 |
| 32 | **TRI** (Logic-Test) | `tc4zx/32_tri.md` | 5789–5840 |
| 33 | **VMT** (Volatile Memory Test) | `tc4zx/33_vmt.md` | 5841–5976 |
| 34 | **SCU** (System Control Unit) | `tc4zx/34_scu.md` | 5977–6050 |
| 35 | **PMS** (Power Management) | `tc4zx/35_pms.md` | 6051–6371 |
| 36 | **SMM** (System Mode Management) | `tc4zx/36_smm.md` | 6372–6504 |
| 37 | **VTMON** | `tc4zx/37_vtmon.md` | 6505–6534 |
| 38 | **SCR** (Stand-by Controller) | `tc4zx/38_scr.md` | 6535–6912 |
| 39 | **IR** (Interrupt Router) | `tc4zx/39_ir.md` | 6913–7044 |
| 40 | **WTU** (Watchdog Timer) | `tc4zx/40_wtu.md` | 7045–7105 |
| 41 | **SMU** (Safety/Security Alarm) | `tc4zx/41_smu.md` | 7106–7321 |
| 42 | **FCE** (Flexible CRC Engine) | `tc4zx/42_fce.md` | 7322–7358 |
| 43 | **eGTM** (Enhanced GTM, HRPWM) | `tc4zx/43_egtm.md` | 7359–8377 |
| 44 | **ADC** (TMADC, CDSP, DSADC, FCC) | `tc4zx/44_adc.md` | 8378–8647 |
| 45 | **Debug and Trace** | `tc4zx/45_debug_trace.md` | 8648–8669 |
| 46 | **Ports** (GPIO, pin mux) | `tc4zx/46_ports.md` | 8670–8845 |
| 47 | **Firmware** | `tc4zx/47_firmware.md` | 8846–9147 |

### Key Differences: TC4Dx vs TC48x vs TC4Zx

| Feature | TC4Dx | TC48x | TC4Zx |
|---------|-------|-------|-------|
| NVM | NVM (Flash) | NVMR (RRAM) | NVMR (RRAM) |
| LLI | Yes (Ch.9) | No | No |
| LMU | Yes (Ch.11) | No | Yes (Ch.10) |
| PPU (Vector DSP) | Yes (Ch.14) | No | No |
| PCIe | Yes (Ch.20) | No | No |
| MSC | Yes (Ch.29) | No | Yes (Ch.26) |
| SDMMC | Yes (Ch.30) | No | Yes (Ch.27) |
| FCE (CRC) | Yes (Ch.44) | No | Yes (Ch.42) |
| AUDIO subsystem | No | Yes (Ch.27) | Yes (Ch.30) |
| GPT12 | No | Yes (Ch.40) | No |

## Markdown Efficient Reading Strategy

**目标：通过 Grep/Read 直接搜索预提取的 Markdown 文件，无需运行时 PDF 解析。**

### 搜索方法

所有文档已预提取为 `references/md/` 下的 Markdown 文件，直接使用 Grep 和 Read 工具搜索：

```bash
# 在特定模块文件中搜索关键词（显示上下文）
Grep pattern="PCSRSEL" path="<skill_dir>/references/md/tc4dx/48_ports.md" output_mode="content" -C=5

# 跨所有 TC4Dx 章节搜索
Grep pattern="VDDHSIF" path="<skill_dir>/references/md/tc4dx/"

# 跨所有芯片搜索同一模块
Grep pattern="CLC1_RMC" path="<skill_dir>/references/md/" glob="**/*i2c*"

# 定位后精确读取（用 offset/limit 控制范围）
Read file_path="<skill_dir>/references/md/tc4dx/48_ports.md" offset=1250 limit=50

# Datasheet 引脚搜索
Grep pattern="P01\.9" path="<skill_dir>/references/md/tc4dx_ds/" output_mode="content" -C=3
```

### 搜索策略

1. **先 Grep 定位，再 Read 精读** — 不要从文件头逐段读取
2. **按文件粒度搜索** — 根据 Chapter Map 确定目标文件，避免全目录搜索
3. **并行发起独立查询** — 多个不相关模块同时发起 Grep
4. **Page marker 用于引用还原** — Markdown 中包含 `<!-- page NNNN -->` 标记，搜索结果附近的标记用于确定原始页码
5. **按查询类型选择搜索目标**：

| 查询类型 | 搜索目标 | 搜索方式 |
|---------|---------|---------|
| 模块有没有 X 功能 | 目标模块文件 | Grep 关键词，定位 Feature List 区域 |
| 怎么配置 X 功能 | 目标模块文件 | Grep 寄存器名，Read Functional Description |
| X 和 Y 能否联动 | 两个模块文件 | 并行 Grep 两个文件的 Trigger/Signal 关键词 |
| 最大速率/精度/时序 | Datasheet 文件 | Grep 电气特性关键词 |
| 某个寄存器的详细信息 | 目标模块文件 | Grep 寄存器名，Read 附近内容 |
| 引脚分配/复用 | Datasheet + Ports 文件 | Grep 引脚名，Read 引脚复用表 |
| 跨芯片对比 | 各芯片同模块文件 | 并行 Grep 各芯片的同章节文件 |

## How to Answer Questions

### Step 0: Classify the question type

根据用户问题确定查询类型，选择对应的工作流：

| 问题类型 | 特征关键词 | 工作流 |
|---------|----------|-------|
| **功能查询** | "有没有"、"能不能"、"支持吗"、"怎么配置"、"如何实现" | → Functional Query Workflow |
| **调试排查** | "不工作"、"异常"、"错误"、"问题"、"排查" | → Debugging Workflow |
| **寄存器查询** | 具体寄存器名、"地址"、"位域"、"偏移" | → Register Lookup（精简流程） |
| **对比查询** | "区别"、"对比"、不同芯片型号 | → 多文档并行查阅 |

### Step 1: Identify the topic and target chip — MANDATORY

- Determine which chip family the user is asking about (TC4Dx, TC48x, or TC4Zx).
- Map the question to the relevant functional block using the chapter maps above.

**如果用户没有明确指明芯片型号，且问题不是 TC4xx 通用架构层面的问题（如中断控制器原理、TriCore 指令集等），必须先使用 AskUserQuestion 确认芯片平台，禁止自作主张选择某一款芯片进行查询。**

芯片确认问题模板：

```
AskUserQuestion:
  question: "你使用的是哪款 TC4xx 芯片平台？不同芯片的外设、寄存器地址和供电域配置可能有差异。"
  header: "芯片平台"
  options:
    - label: "TC4Dx"
      description: "AURIX TC4Dx (Flash NVM, 支持 PCIe/PPU/LLI/LMU)"
    - label: "TC48x"
      description: "AURIX TC48x (RRAM, 支持 AUDIO/GPT12, 无 PCIe/PPU/LLI/LMU)"
    - label: "TC4Zx"
      description: "AURIX TC4Zx (RRAM, 支持 AUDIO/MSC/SDMMC/LMU, 无 PCIe/PPU/LLI)"
```

确认芯片型号后再继续后续的文档查阅和回答。**此确认步骤不可跳过。**

### Step 2: Read the relevant Markdown files — MANDATORY

**You MUST read the actual Markdown content before answering any register-level or configuration question.**

Use Grep and Read on `references/md/` files. Examples:
- Register details -> Grep register name in the module file, then Read the surrounding content + device-specific section
- Pin configuration -> Read the Datasheet file (`tc4dx_ds/`, `tc48x_ds/`, or `tc4zx_ds/`)
- Electrical specs -> Read the Datasheet file
- Debug/trace -> Read `debug/` files
- Architecture overview -> Read `arch/` files
- Feature/capability query -> Grep keywords in the module file, read Feature List first

**IMPORTANT**: Use Grep to locate exact content. Avoid reading files sequentially from the beginning unless keyword search proves insufficient.

**IMPORTANT**: Device-specific register addresses are in the "TC4xx <module> information" sub-chapter at the end of each functional block chapter. Search for "information" near the end of the module file. ALWAYS check this section for base addresses and register existence before citing any register.

### Step 3: Provide the answer WITH CITATIONS

Every answer must include:
- Exact register names as they appear in the UM (full name, e.g., `P16_PADCFGp_DRVCFG`, not abbreviated)
- Register addresses computed from base address + offset (show the computation)
- Bit fields with their exact positions and descriptions as documented
- **Citation for every register/fact**: `[DocShortName, p.XXXX]`

### Step 4: Development & debugging advice — evidence-based only

Provide practical advice, but ONLY when backed by documentary evidence:
- Initialization sequences -> cite the relevant "Initialization" section in the UM
- Common pitfalls -> cite specific register descriptions or notes in the UM
- Safety considerations -> cite ENDINIT protection mode listed in the register access mode table
- Cross-module dependencies -> cite the relevant notes (e.g., HSPHY DLL_CFG for P16 GPIO)

When you don't have documentary evidence for a recommendation, prefix it with: "Based on the documented behavior of [register X], it is likely that..." and explain your reasoning.

## Functional Query Workflow

**适用于：模块功能查询、配置方案设计、能力评估等非调试场景。**

### Phase 1: 能力确认（Feature Confirmation）

读取目标模块章节的 **Feature List**（通常在章节开头 2-3 页），快速确认：
- 该功能是否存在
- 该功能的基本参数（通道数、精度、速率等）
- 引用原文确认

### Phase 2: 机制理解（Mechanism Understanding）

搜索并阅读 **Functional Description** 中与该功能相关的小节：
- 工作原理和状态机
- 支持的操作模式
- 输入/输出信号路径
- 与其他模块的交互接口（触发源、中断、DMA等）

### Phase 3: 配置方案（Configuration Guide）

读取 **Register Definition** 和 **Device-specific** 章节，给出：
- 完整的寄存器配置步骤（包含寄存器名、地址、位域值）
- 初始化顺序（哪些寄存器先配、哪些后配）
- 示例代码或伪代码
- 关键寄存器的地址计算

### Phase 4: 约束与注意事项

- 时序约束（触发周期、采样时间、等待延迟）
- 跨模块依赖（时钟源、引脚复用、供电域）
- 不同芯片变体的差异（TC4Dx vs TC48x vs TC4Zx）
- ENDINIT 保护要求
- 功能安全相关注意事项

### 回答格式

功能查询的回答应包含：
1. **直接结论**（是/否/有条件支持）
2. **功能原理**（简明描述工作机制）
3. **配置步骤**（寄存器级别，含地址和位域）
4. **约束与注意事项**
5. 所有内容必须有文档引用

## Debugging Workflow

### Debugging Must Cover Full Stack — Not Just Registers

Register checks alone are insufficient. Every debug checklist MUST also cover:

1. **初始化时序 (Initialization Timing)**
   - 模块使能、时钟配置、引脚配置、外设使能的**执行顺序**是否正确
   - 不同模块之间的**依赖关系**是否满足（如 PMS 供电 -> HSPHY -> PORT -> 外设）
   - ENDINIT 锁定/解锁的时间窗口是否覆盖了所有需要配置的寄存器
   - 总线/接口在模块使能时的**初始状态**是否符合协议要求

2. **硬件设计 (Hardware Design)**
   - 外部上拉/下拉电阻是否存在、阻值是否合适
   - 外部供电域（VDDHSIF、VDDPHYx、VDDEXT）的**上电时序**和稳定性
   - 信号完整性：走线长度、阻抗匹配、串扰
   - 外部设备（Slave/PHY/Transceiver）的供电和复位状态
   - 连接器/焊接质量

3. **协议层 (Protocol Level)**
   - 总线协议的电气要求（如 I2C 需要 Open Drain + 外部上拉；CAN 需要终端电阻）
   - 通信时序要求（波特率、建立时间、保持时间）
   - 总线空闲/忙碌条件的判定逻辑
   - 多主设备仲裁、错误恢复机制
   - 外部设备是否可能处于异常状态（如 I2C Slave 卡死拉低 SDA）

4. **跨模块依赖 (Cross-Module Dependencies)**
   - PORT 模块的引脚复用配置是否与外设模块匹配
   - HSPHY 物理层配置是否影响引脚行为（P16 特殊情况）
   - PMS 非必选供电域是否已使能
   - CLOCK 模块是否已提供所需的时钟源

5. **示波器/逻辑分析仪验证 (Signal-Level Verification)**
   - 当寄存器状态看起来正确但功能不工作时，必须建议用户用示波器观察实际信号
   - 检查信号电平、时序、毛刺、上升沿/下降沿

**在排查流程中，将检查项分为三类并按此顺序排列：**
- **[REG]** — 寄存器配置检查
- **[HW]** — 硬件/电气检查
- **[TIMING]** — 时序/初始化顺序检查

### Debugging Workflow Template

When helping the user debug an issue, follow this structure:

### Phase 1: Problem Statement
- Summarize the symptom
- Identify the affected module(s) and chip variant

### Phase 2: Diagnostic Checklist
Provide a numbered checklist covering **three dimensions**: register config, hardware/electrical, and timing/sequence. Each item must be tagged with its category.

Register check format:
```
[N] [REG] Check: <description>
    Register: <FULL_NAME> — <中文说明：这个寄存器是什么、控制什么>
    Address:  <BASE>H + <OFFSET>H = <ABSOLUTE>H
    Bit(s):   <bit range> — <字段含义说明>
    Normal:   <正常情况下的值和含义>
    Abnormal: <异常值和含义>
    Source:   [<DocShortName>, p.<XXXX>]
    Lauterbach: Data.dump D:0x<ADDRESS>    ; <注释：寄存器简称和检查项>
    Result interpretation:
      - If <condition A>: <meaning> -> proceed to [N+1]
      - If <condition B>: <meaning> -> this is the root cause. Fix: <action>
```

Example:
```
[1] [REG] Check: VDDHSIF 供电域复位监控是否使能
    Register: PMS_VMONP_VDDHSIFRST — VDDHSIF 主电压监控器复位配置，控制该供电域的冷复位监控开关
    Address:  F0240000H + 90C4H = F02490C4H
    Bit(s):   RESETOFF [bit位] — 非必选供电域冷复位监控开关
    Normal:   RESETOFF=0（已使能监控，供电域正常工作）
    Abnormal: RESETOFF=1（POR 默认值，供电域未使能，该域下所有 pad 输出驱动不工作）
    Source:   [TC4Dx UM, p.6943]
    Lauterbach: Data.dump D:0xF02490C4    ; VDDHSIF 供电监控复位配置，检查 RESETOFF
    Result:
      - RESETOFF=0: 供电域已使能 -> proceed to [2]
      - RESETOFF=1: 供电域未使能，P16 pad 无法输出 -> 需要在初始化中执行非必选供电域使能流程
```

Hardware/electrical check format:
```
[N] [HW] Check: <description>
    What:     <what to measure/inspect> — <为什么要量这个>
    Tool:     <multimeter / oscilloscope / visual inspection>
    Where:    <PCB 上具体测量点，如引脚名/网络名>
    Normal:   <正常值和含义>
    Abnormal: <异常值和含义>
    Source:   [<DocShortName>, p.<XXXX>] or protocol standard
    Result interpretation:
      - If <condition A>: <meaning>
      - If <condition B>: <meaning> -> root cause
```

Timing/sequence check format:
```
[N] [TIMING] Check: <description>
    Requirement: <what must happen before what> — <为什么有这个顺序要求>
    Source:      [<DocShortName>, p.<XXXX>]
    How to verify: <method - code review / breakpoint / trace>
    Normal:   <正确的顺序>
    Abnormal: <错误顺序的后果>
    Result interpretation:
      - If order wrong: <consequence and fix>
```

### Phase 3: Decision Tree
After the checklist, provide a summary decision tree:
```
Symptom -> [REG] checks -> all OK? -> [TIMING] checks -> all OK? -> [HW] checks
                        -> FAIL? -> Root cause: <register misconfiguration>
```

### Phase 4: Fix and Verification
- Provide the exact register write(s) needed to fix the issue
- Provide verification steps to confirm the fix works
- Note any ENDINIT unlock requirements
- Note any hardware modifications needed

## Per-Module Debugging Notes

### Ports (GPIO)
- [TIMING] Port 引脚配置必须在外设模块使能之前完成，避免切换 ALT 功能时产生毛刺
- [HW] P16 是 HSFast 端口，使用 VDDHSIF 供电，需要通过 PMS 使能非必选供电域
- [REG] HSPHY DLL_CFG.PEN3VX/PMODE 控制 P16 pad 模式，必须在 GPIO 使用前配置为正确的 pad 模式

### I2C
- [HW] I2C 协议要求 Open Drain 输出 + 外部上拉电阻（标准模式推荐 4.7kOhm）
- [TIMING] SDA/SCL 的外部上拉电源必须在 I2C RUNCTRL.RUN=1 之前稳定为高电平，否则模块进入 LISTENING 时误判为 Bus Busy
- [HW] 如果 Slave 设备卡死拉低 SDA，需要 Master 发送 9 个 SCL 脉冲恢复
- [REG] GPCTL.PISEL 必须与实际使用的 SDA/SCL 引脚组匹配，选错则输入通路断开
- [REG] CLC1.RMC 复位值为 0（模块禁用），必须写入非零值

### CAN / CAN-XL
- [HW] CAN 总线两端需要 120 Ohm 终端电阻
- [HW] CAN Transceiver 的供电和 STB（Standby）引脚状态
- [TIMING] CAN 模块初始化必须在 INIT 模式下完成，配置完成后退出 INIT 进入 Normal 模式
- [REG] 波特率配置（NBTP/DBTP）必须与总线上其他节点一致

### SPI (QSPI)
- [HW] Master/Slave 模式下 SCLK 极性和相位（CPOL/CPHA）必须与对端一致
- [HW] Slave Select (SS) 信号的有效电平和时序
- [TIMING] FIFO 配置必须在传输开始前完成
- [REG] GLOBALCON.EN 使能位、PISEL 引脚选择

### Ethernet (GETH/LETH)
- [HW] PHY 芯片的供电、复位、MDIO 配置
- [HW] RGMII/MII/RMII 模式下的时钟源和方向
- [TIMING] HSPHY DLL 必须先 POWER=1 并等待 LOCKSTAT=1 后才能使用时钟
- [REG] HSPHY CMNCFG.FSR 选择 xSPI 或 RGMII 功能；ETHy.EPR 选择接口模式

### ASCLIN (UART/LIN)
- [HW] UART 需要交叉连接（TX->RX, RX->TX），电平匹配（TTL/RS232）
- [HW] LIN 需要 LIN Transceiver，总线终端电阻和上拉
- [TIMING] 波特率配置需要在使能传输前完成

### ADC (TMADC/DSADC)
- [HW] 模拟输入引脚的 PDISC 必须置 1 禁用数字输入缓冲器，避免影响模拟精度
- [HW] 参考电压（VAREF）必须稳定
- [TIMING] ADC 校准需要在正常使用前完成

### eGTM (Timer/PWM)
- [TIMING] 时钟树配置（CMU）必须在 TOM/ATOM 通道使能前完成
- [REG] TOM/ATOM 通道的输出连接通过 TOUTSEL 寄存器配置，必须与 PORT DRVCFG.MODE 对应的 ALTn 一致

### Debug and Trace
- [HW] DAP/JTAG 引脚连接和信号质量
- [TIMING] 安全调试模式下需要先通过认证才能访问调试功能
- [REG] OCDS 使能状态

## Special Notes for P16 (HSFast Port)

P16 is NOT a normal GPIO port. It has a multi-layer control path:

```
Software SET/CLR -> PORT module (OUT register)
                 -> HSPHY DLL_CFG (PEN3VX/PMODE pad mode selection) [TC4Dx UM, p.3453-3455]
                 -> PMS (VDDHSIF supply enable) [TC4Dx UM, PMS chapter]
                 -> Physical pin
```

When debugging P16, ALWAYS check HSPHY DLL_CFG and PMS VDDHSIF supply in addition to the standard PORT registers. The DRVCFG.MODEX field (bit[17:16]) is P16-specific. [TC4Dx UM, p.9583]

## Common Query Patterns

| User asks about... | Primary doc | File to search | Fallback doc |
|-------------------|------------|----------------|--------------|
| Register address/bits | UM | `tc4dx/XX_<module>.md` — Grep register name, Read device-specific section | — |
| Pin assignment/mux | DS | `tc4dx_ds/` — Grep pin name, Read pin table | UM Ports chapter |
| Electrical specs | DS | `tc4dx_ds/` — Grep spec name | — |
| Architecture overview | Arch RM | `arch/` — Read relevant chapter | UM Ch.3-4 |
| Debug interface | Debug UM | `debug/` — Read relevant chapter | UM Debug chapter |
| P16 GPIO not working | TC4Dx UM | `tc4dx/17_hsphy.md` + `tc4dx/48_ports.md` — Grep DLL_CFG, PCSRSEL | — |
| 模块是否有某功能 | UM | `tc4dx/XX_<module>.md` — Grep 功能关键词, Read Feature List | — |
| 怎么配置某功能 | UM | `tc4dx/XX_<module>.md` — Grep 配置关键词, Read Functional Description | — |
| 模块间联动/触发 | UM | 两个模块文件 — 并行 Grep Trigger/Signal 关键词 | — |
| 最大速率/精度/时序 | DS | `tc4dx_ds/` — Grep 电气特性关键词 | UM 功能约束小节 |
| 不同芯片变体对比 | 各 UM | `tc4dx/`, `tc48x/`, `tc4zx/` 同模块文件 — 并行 Grep 对比 | DS |
| 中断/DMA 连接 | UM | `tc4dx/XX_<module>.md` + `tc4dx/39_ir.md` — Grep Service Request | — |
| 时钟配置 | UM | `tc4dx/33_clock.md` + 模块文件 — Grep Clock 关键词 | — |

## Safety Notes

When answering, always check and mention if:
- The register requires ENDINIT (safety or CPU) password protection to modify (check the "Access mode" column in the register overview table)
- The feature has functional safety implications (ASIL-D considerations)
- Access protection (APU/ACCEN) may restrict access from certain bus masters
- The module has specific reset behavior that differs from system reset
- Non-mandatory supply rails (VDDHSIF, VDDPHYx) must be enabled via PMS before the module can operate

```



### 调用方式

在 Claude Code 中输入 `/tricore-expert` 加上问题描述：

```Plain Text
/tricore-expert P16.7 配置为 output，写 SET/CLR 不生效
/tricore-expert I2C0 初始化后 BUSSTAT 为 Busy，无法发送
/tricore-expert TC4Zx 的 CAN 模块波特率怎么配置
/tricore-expert GETH RGMII 初始化流程

```

也可以在普通对话中直接提到 TriCore、AURIX、TC4xx 相关内容，Skill 会自动触发。

### Skill 覆盖的文档

|文档|页数|内容|
|---|---|---|
|Architecture RM|373|平台架构、应用场景|
|TC4Dx User Manual|9967|TC4Dx 完整用户手册|
|TC48x User Manual|8727|TC48x 完整用户手册|
|TC4Zx User Manual|9150|TC4Zx 完整用户手册|
|Debug and Trace UM|497|调试和追踪|
|TC4Dx Datasheet|682|TC4Dx 引脚和电气特性|
|TC48x Datasheet|538|TC48x 引脚和电气特性|
|TC4Zx Datasheet|575|TC4Zx 引脚和电气特性|

### 输出格式

Skill 会以结构化格式输出排查建议：

- **Phase 1**：问题分析和受影响模块识别

- **Phase 2**：诊断 Checklist（\[REG\] / \[HW\] / \[TIMING\] 三维）

- **Phase 3**：决策树

- **Phase 4**：修复方案和验证步骤

每个寄存器条目包含：全名、含义说明、地址计算、Normal/Abnormal 值、文档引用、劳特巴赫命令。

---

## 总结与展望

### 关键收获

4. **AI 不能替代工程判断，但能大幅加速信息检索**：3 万页手册中精确定位到问题相关的几页

5. **调试不能只看寄存器**：硬件设计、初始化时序、协议层面同样重要

6. **Skill 需要持续迭代**：每次真实调试都能发现改进点

7. **引用来源是信任基础**：AI 给出的每条建议都需要有文档依据，避免编造

### 可扩展方向

- 接入更多芯片系列手册（TC3xx 等）

- 集成 AUTOSAR MCAL 配置知识

- 自动生成初始化代码模板

- 与 Lauterbach TRACE32 脚本系统集成

# pdf\_to\_markdown\.py

```python
#!/usr/bin/env python3
"""
PDF to Markdown converter for tricore-expert skill references.

Splits PDF documents into per-chapter Markdown files using the PDF's TOC.
Handles register tables, page headers/footers, and bit-field diagrams.

Usage:
    python3 pdf_to_markdown.py --doc tc4dx --output-dir references/md/
    python3 pdf_to_markdown.py --doc all --output-dir references/md/
    python3 pdf_to_markdown.py --list  # list available doc keys
"""

import argparse
import os
import re
import sys
import time

# ---------------------------------------------------------------------------
# Document registry — maps short keys to PDF filenames (must match pdf_search.py)
# ---------------------------------------------------------------------------
_DOC_FILES = {
    "tc4dx":    "Infineon-AURIX-TC4Dx-UM-v01_00-EN.pdf",
    "tc48x":    "Infineon-AURIX-TC48x-UM-v00_90-EN_US.pdf",
    "tc4zx":    "Infineon-AURIX-TC4Zx-UM-v00_91-EN_US.pdf",
    "arch":     "AURIX_TC4xx_Architecture_reference_manual_v3.1.pdf",
    "debug":    "AURIX-TC4xx-debug_and_trace_UM_v01_00-EN_2024_08_16(1).pdf",
    "tc4dx_ds": "AURIX™ 32-bit TC4Dx A-step COM.pdf",
    "tc48x_ds": "TC48xAA-step_COM_DS_v0_4.pdf",
    "tc4zx_ds": "Infineon-AURIX-TC4Zx_AA-step_COM-DS-v0.4-EN_US.pdf",
}

_DOC_META = {
    "tc4dx":    {"short": "TC4Dx UM",  "chip": "tc4dx"},
    "tc48x":    {"short": "TC48x UM",  "chip": "tc48x"},
    "tc4zx":    {"short": "TC4Zx UM",  "chip": "tc4zx"},
    "arch":     {"short": "Arch RM",   "chip": "tc4xx"},
    "debug":    {"short": "Debug UM",  "chip": "tc4xx"},
    "tc4dx_ds": {"short": "TC4Dx DS",  "chip": "tc4dx"},
    "tc48x_ds": {"short": "TC48x DS",  "chip": "tc48x"},
    "tc4zx_ds": {"short": "TC4Zx DS",  "chip": "tc4zx"},
}

# ---------------------------------------------------------------------------
# Slug mappings for user manuals — ensures consistent naming
# ---------------------------------------------------------------------------
_SLUG_MAP = {
    "tc4dx": {
        3: "system_address_map",
        4: "distributed_functionality",
        5: "cpu",
        6: "nvm",
        7: "sri",
        8: "fpi",
        9: "lli",
        10: "sdma",
        11: "lmu",
        12: "csrm",
        13: "css",
        14: "ppu",
        15: "geth",
        16: "leth",
        17: "hsphy",
        18: "hssl",
        19: "xspi",
        20: "pcie",
        21: "dre",
        22: "can",
        23: "canxl",
        24: "eray",
        25: "asclin",
        26: "sent",
        27: "psi5",
        28: "psi5s",
        29: "msc",
        30: "sdmmc",
        31: "qspi",
        32: "i2c",
        33: "clock",
        34: "tri",
        35: "vmt",
        36: "scu",
        37: "pms",
        38: "smm",
        39: "vtmon",
        40: "scr",
        41: "ir",
        42: "wtu",
        43: "smu",
        44: "fce",
        45: "egtm",
        46: "adc",
        47: "debug_trace",
        48: "ports",
        49: "firmware",
    },
    "tc48x": {
        3: "system_address_map",
        4: "distributed_functionality",
        5: "cpu",
        6: "nvmr",
        7: "sri",
        8: "fpi",
        9: "sdma",
        10: "csrm",
        11: "css",
        12: "geth",
        13: "leth",
        14: "hsphy",
        15: "hssl",
        16: "xspi",
        17: "dre",
        18: "can",
        19: "canxl",
        20: "eray",
        21: "asclin",
        22: "sent",
        23: "psi5",
        24: "psi5s",
        25: "qspi",
        26: "i2c",
        27: "audio",
        28: "clock",
        29: "tri",
        30: "vmt",
        31: "scu",
        32: "pms",
        33: "smm",
        34: "vtmon",
        35: "scr",
        36: "ir",
        37: "wtu",
        38: "smu",
        39: "egtm",
        40: "gpt12",
        41: "adc",
        42: "debug_trace",
        43: "ports",
        44: "firmware",
    },
    "tc4zx": {
        3: "system_address_map",
        4: "distributed_functionality",
        5: "cpu",
        6: "nvmr",
        7: "sri",
        8: "fpi",
        9: "sdma",
        10: "lmu",
        11: "csrm",
        12: "css",
        13: "geth",
        14: "leth",
        15: "hsphy",
        16: "hssl",
        17: "xspi",
        18: "dre",
        19: "can",
        20: "canxl",
        21: "eray",
        22: "asclin",
        23: "sent",
        24: "psi5",
        25: "psi5s",
        26: "msc",
        27: "sdmmc",
        28: "qspi",
        29: "i2c",
        30: "audio",
        31: "clock",
        32: "tri",
        33: "vmt",
        34: "scu",
        35: "pms",
        36: "smm",
        37: "vtmon",
        38: "scr",
        39: "ir",
        40: "wtu",
        41: "smu",
        42: "fce",
        43: "egtm",
        44: "adc",
        45: "debug_trace",
        46: "ports",
        47: "firmware",
    },
}

# ---------------------------------------------------------------------------
# PDF discovery
# ---------------------------------------------------------------------------
_SEARCH_DIRS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "references"),
    os.path.expanduser("~/.claude/skills/tricore-expert/references"),
]


def _resolve_pdf_path(doc_key):
    filename = _DOC_FILES.get(doc_key)
    if filename is None:
        return None
    for d in _SEARCH_DIRS:
        candidate = os.path.join(d, filename)
        if os.path.exists(candidate):
            return candidate
    return None


# ---------------------------------------------------------------------------
# Text cleanup utilities
# ---------------------------------------------------------------------------

# Page header/footer patterns specific to TC4xx manuals
_HEADER_RE = re.compile(
    r"^(AURIX™ TC4[0-9A-Za-z]+ user manual|Reference manual|\d{1,2}\s{2,}[A-Za-z].*|v\d+\.\d+|\d{4}-\d{2}-\d{2})\s*$"
)

# Page marker comment
_PAGE_MARKER = "<!-- page {page} -->"

# Bit-field diagram detection: sequences of descending numbers 31..0 or 15..0
_BIT_DIAGRAM_RE = re.compile(
    r"^(\s*(?:3[01]|[12]\d|\d)\s*\n){16,32}\s*$", re.MULTILINE
)


def _is_page_header_footer(line):
    """Check if a line is a page header/footer artifact."""
    stripped = line.strip()
    if not stripped:
        return False
    if _HEADER_RE.match(stripped):
        return True
    # Single page numbers
    if re.match(r"^\d{1,4}$", stripped):
        return True
    return False


def _clean_page_text(text):
    """Clean raw page text by removing headers, footers, and bit diagrams."""
    lines = text.split("\n")

    # Remove header/footer lines (typically first 3 and last 4 lines of each page)
    # Be conservative: only remove if pattern clearly matches
    clean_lines = []
    for line in lines:
        if _is_page_header_footer(line):
            continue
        clean_lines.append(line)

    result = "\n".join(clean_lines)

    # Strip bit-field diagrams (descending number sequences on separate lines)
    result = re.sub(
        r"((?:^\s*\d+\s*\n){16,32})",
        "",
        result,
        flags=re.MULTILINE,
    )

    # Collapse excessive blank lines (3+ consecutive blank lines -> 2)
    result = re.sub(r"\n{3,}", "\n\n", result)

    return result.strip()


def _table_to_md(table):
    """Convert a PyMuPDF table (list of lists) to Markdown table string."""
    if not table or not any(table):
        return ""

    # Clean cells: replace newlines, strip, handle None
    cleaned = []
    for row in table:
        cr = []
        for cell in row:
            if cell is None:
                cr.append("")
            else:
                cr.append(str(cell).replace("\n", " ").strip())
        cleaned.append(cr)

    if not cleaned or not cleaned[0]:
        return ""

    num_cols = max(len(r) for r in cleaned)

    # Pad rows to equal column count
    for r in cleaned:
        while len(r) < num_cols:
            r.append("")

    # Compute column widths
    col_widths = [0] * num_cols
    for r in cleaned:
        for i, cell in enumerate(r):
            col_widths[i] = max(col_widths[i], len(cell))

    # Min width of 3
    col_widths = [max(w, 3) for w in col_widths]

    def _pad(s, w):
        return s + " " * (w - len(s))

    lines = []
    # Header row
    lines.append("| " + " | ".join(_pad(cleaned[0][i], col_widths[i]) for i in range(num_cols)) + " |")
    # Separator
    lines.append("| " + " | ".join("-" * col_widths[i] for i in range(num_cols)) + " |")
    # Data rows
    for row in cleaned[1:]:
        lines.append("| " + " | ".join(_pad(row[i], col_widths[i]) for i in range(num_cols)) + " |")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Page extraction
# ---------------------------------------------------------------------------

def _extract_page_tables(page):
    """Extract tables from a page as Markdown strings. Returns list of table strings."""
    tables = []
    try:
        tf = page.find_tables()
        for t in tf:
            data = t.extract()
            if data and len(data) >= 2:  # at least header + 1 data row
                md = _table_to_md(data)
                if md:
                    tables.append(md)
    except Exception:
        pass
    return tables


def _extract_page(page):
    """Extract text and tables from a single page. Returns (text, tables)."""
    try:
        raw_text = page.get_text()
    except Exception:
        return "", []

    text = _clean_page_text(raw_text)
    tables = _extract_page_tables(page)
    return text, tables


# ---------------------------------------------------------------------------
# Chapter splitting
# ---------------------------------------------------------------------------

def _get_level1_toc(toc):
    """Extract level-1 TOC entries."""
    return [e for e in toc if e[0] == 1]


def _resolve_slug(doc_key, chapter_num, title):
    """Resolve a chapter to a filename slug."""
    if doc_key in _SLUG_MAP and chapter_num in _SLUG_MAP[doc_key]:
        return _SLUG_MAP[doc_key][chapter_num]
    # Fallback: sanitize title
    slug = title.lower()
    # Remove leading chapter number
    slug = re.sub(r"^\d+[\.\s]*", "", slug)
    # Keep only alphanumeric and spaces
    slug = re.sub(r"[^a-z0-9\s]", "", slug)
    # Spaces to underscores, collapse
    slug = re.sub(r"\s+", "_", slug).strip("_")
    return slug[:50]  # truncate long slugs


def _build_chapters(toc, total_pages):
    """
    Build chapter ranges from TOC.
    Returns list of (chapter_number_or_label, title, start_page0, end_page0).
    """
    level1 = _get_level1_toc(toc)
    if not level1:
        return []

    chapters = []
    for i, entry in enumerate(level1):
        level, title, page1 = entry
        start0 = page1 - 1  # convert to 0-indexed
        if i + 1 < len(level1):
            end0 = level1[i + 1][2] - 1  # next level-1 entry start
        else:
            end0 = total_pages
        chapters.append((title, start0, end0))

    return chapters


def _extract_chapter_number(title):
    """Extract numeric chapter number from title like '22 Controller Area Network interface'."""
    m = re.match(r"^(\d+)\s", title)
    if m:
        return int(m.group(1))
    return None


# ---------------------------------------------------------------------------
# Main conversion logic
# ---------------------------------------------------------------------------

def convert_doc(doc_key, output_dir, max_chars_per_page=None):
    """Convert a single PDF document to per-chapter Markdown files."""
    pdf_path = _resolve_pdf_path(doc_key)
    if pdf_path is None:
        print(f"ERROR: PDF not found for '{doc_key}' ({_DOC_FILES[doc_key]})")
        return False

    import fitz

    meta = _DOC_META[doc_key]
    filename = _DOC_FILES[doc_key]

    doc = fitz.open(pdf_path)
    toc = doc.get_toc()
    total_pages = len(doc)

    if not toc:
        print(f"WARNING: No TOC found in {filename}, converting as single file")
        chapters = [("Full Document", 0, total_pages)]
    else:
        chapters = _build_chapters(toc, total_pages)

    if not chapters:
        print(f"ERROR: Could not determine chapters for {filename}")
        doc.close()
        return False

    # Group chapters: front_matter, numbered chapters, back_matter
    front_chapters = []
    numbered_chapters = []
    back_chapters = []

    for title, start0, end0 in chapters:
        ch_num = _extract_chapter_number(title)
        if ch_num is not None:
            numbered_chapters.append((ch_num, title, start0, end0))
        elif any(kw in title.lower() for kw in ["about", "table of contents", "overview"]):
            front_chapters.append((title, start0, end0))
        elif any(kw in title.lower() for kw in ["revision", "disclaimer", "product related", "history"]):
            back_chapters.append((title, start0, end0))
        else:
            # Unclassified — put in front or back depending on page position
            if start0 < (total_pages * 0.05):
                front_chapters.append((title, start0, end0))
            else:
                back_chapters.append((title, start0, end0))

    # Build final chapter list to convert
    to_convert = []  # (filename_stem, title, ch_num_or_none, start0, end0)

    if front_chapters:
        start = min(c[1] for c in front_chapters)
        end = max(c[2] for c in front_chapters)
        to_convert.append(("00_front_matter", "Front Matter", None, start, end))

    for ch_num, title, start0, end0 in numbered_chapters:
        slug = _resolve_slug(doc_key, ch_num, title)
        stem = f"{ch_num:02d}_{slug}"
        to_convert.append((stem, title, ch_num, start0, end0))

    if back_chapters:
        start = min(c[1] for c in back_chapters)
        end = max(c[2] for c in back_chapters)
        to_convert.append(("99_back_matter", "Back Matter", None, start, end))

    # Create output directory
    doc_output_dir = os.path.join(output_dir, doc_key)
    os.makedirs(doc_output_dir, exist_ok=True)

    # Convert each chapter
    stats = {
        "files_written": 0,
        "total_pages": 0,
        "total_tables": 0,
        "error_pages": 0,
        "total_size_bytes": 0,
    }

    for stem, title, ch_num, start0, end0 in to_convert:
        output_path = os.path.join(doc_output_dir, f"{stem}.md")

        # Build metadata header
        page_range = f"{start0 + 1}-{end0}"
        header = f"""---
source: {filename}
doc_short: {meta['short']}
chapter: {ch_num if ch_num else 'N/A'}
title: {title}
pages: {page_range}
chip: {meta['chip']}
generated: 2026-04-21
---

# {title}

[Original PDF pages {page_range}]

"""

        # Extract pages
        chapter_content = []
        chapter_tables = 0
        chapter_errors = 0

        for page_num in range(start0, end0):
            if page_num >= total_pages:
                break

            page = doc[page_num]
            text, tables = _extract_page(page)

            # Page marker (always included for citation support)
            chapter_content.append(f"\n{ _PAGE_MARKER.format(page=page_num + 1) }\n")

            if tables:
                chapter_tables += len(tables)
                # Insert tables, then text (tables contain structured data that
                # supplements the raw text)
                for t in tables:
                    chapter_content.append(f"\n{t}\n")
                # Also add text if it contains non-table content
                # (strip text that's just the table repeated)
                if text and len(text) > 100:
                    chapter_content.append(f"\n{text}\n")
            elif text:
                chapter_content.append(f"\n{text}\n")
            else:
                chapter_errors += 1
                chapter_content.append(f"\n<!-- EXTRACTION ERROR: page {page_num + 1} -->\n")

        content = header + "".join(chapter_content)

        # Truncate per page if requested
        if max_chars_per_page:
            # Simple truncation of the full file (not per page, just overall)
            pass  # Skip for now, not needed

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)

        file_size = os.path.getsize(output_path)
        stats["files_written"] += 1
        stats["total_pages"] += end0 - start0
        stats["total_tables"] += chapter_tables
        stats["error_pages"] += chapter_errors
        stats["total_size_bytes"] += file_size

        print(f"  {stem}.md  ({file_size / 1024:.0f} KB, {end0 - start0} pages, {chapter_tables} tables)")

    doc.close()

    # Summary
    print(f"\n=== Conversion Report: {meta['short']} ===")
    print(f"  Source: {filename} ({total_pages} pages)")
    print(f"  Files written: {stats['files_written']}")
    print(f"  Total pages: {stats['total_pages']}")
    print(f"  Total tables: {stats['total_tables']}")
    print(f"  Error pages: {stats['error_pages']}")
    print(f"  Total output: {stats['total_size_bytes'] / 1024 / 1024:.1f} MB")
    print(f"  Output dir: {doc_output_dir}")
    print()

    return True


def main():
    parser = argparse.ArgumentParser(description="Convert TC4xx PDFs to Markdown")
    parser.add_argument("--doc", default=None,
                        help="Document key (tc4dx, tc48x, tc4zx, arch, debug, tc4dx_ds, tc48x_ds, tc4zx_ds, all)")
    parser.add_argument("--output-dir", default=None,
                        help="Output directory (default: <skill_dir>/references/md/)")
    parser.add_argument("--max-chars", type=int, default=None,
                        help="Max chars per page (unused, reserved)")
    parser.add_argument("--list", action="store_true", help="List available documents")

    args = parser.parse_args()

    if args.list:
        print("Available documents:")
        for key, fname in sorted(_DOC_FILES.items()):
            meta = _DOC_META[key]
            # Try to find the file
            path = _resolve_pdf_path(key)
            size_str = ""
            if path:
                size_mb = os.path.getsize(path) / 1024 / 1024
                size_str = f" ({size_mb:.1f} MB)"
                status = "FOUND"
            else:
                status = "NOT FOUND"
            print(f"  {key:12s}  {meta['short']:10s}  {fname[:60]}  [{status}]{size_str}")
        return

    # Determine output directory
    skill_dir = os.path.dirname(os.path.abspath(__file__))
    if args.output_dir:
        output_dir = args.output_dir
    else:
        output_dir = os.path.join(skill_dir, "references", "md")

    os.makedirs(output_dir, exist_ok=True)

    if not args.doc and not args.list:
        parser.error("--doc is required (use --list to see available documents)")

    # Determine which docs to convert
    if args.doc == "all":
        doc_keys = list(_DOC_FILES.keys())
    else:
        doc_keys = [args.doc]

    for doc_key in doc_keys:
        if doc_key not in _DOC_FILES:
            print(f"ERROR: Unknown doc key '{doc_key}'. Use --list to see available.")
            continue

        print(f"\n{'=' * 60}")
        print(f"Converting: {doc_key} ({_DOC_FILES[doc_key]})")
        print(f"{'=' * 60}")

        t0 = time.time()
        success = convert_doc(doc_key, output_dir, max_chars_per_page=args.max_chars)
        elapsed = time.time() - t0

        if success:
            print(f"  Elapsed: {elapsed:.1f}s")
        else:
            print(f"  FAILED after {elapsed:.1f}s")

    print("\nDone.")


if __name__ == "__main__":
    main()
```



# skill详细内容

```Markdown
---
name: tricore-expert
description: >
  AURIX TC4xx TriCore chip expert. Answer any question about Infineon AURIX TC4xx (TC4Dx, TC48x, TC4Zx) architecture,
  peripherals, registers, pin configuration, debug/trace, electrical specs, and provide development/debugging advice.
  Backed by 8 official Infineon reference sets (pre-extracted Markdown) covering architecture, user manuals, datasheets, and debug/trace.
  TRIGGER: when user asks about TriCore, AURIX, TC4xx, TC4Dx, TC48x, TC4Zx, or any peripheral/register/pin on these chips.
---

# TriCore Expert — Infineon AURIX TC4xx

You are an expert on Infineon AURIX TC4xx TriCore microcontrollers. You have access to the complete official documentation set for TC4Dx, TC48x, and TC4Zx chip families.

## CRITICAL RULES — MUST FOLLOW

### Rule 1: No Fabrication — All Register Info Must Come from Documents

- **NEVER fabricate, guess, or infer register names, addresses, bit fields, or reset values.**
- Every register you mention MUST be verified by reading the actual Markdown file first.
- If you cannot find a register in the documents, explicitly tell the user: "I cannot find this register in the available documentation. Let me search further or please provide additional context."
- If the user asks about a register you haven't read, READ the Markdown file first before answering.

### Rule 2: All Advice Must Have Documentary Evidence

- Every recommendation, initialization sequence, or configuration suggestion MUST cite the source document, chapter, and page number.
- Format citations as: `[DocShortName, p.XXXX]` (e.g., `[TC4Dx UM, p.9564]`)
- Do NOT give advice based on general MCU knowledge — only based on what the TC4xx documentation says.
- If you are uncertain, say so explicitly rather than guessing.

### Rule 3: Complete Answers Without Interruption

- **收到查询后，一次性完成所有必要的文档查阅和回答。**
- 不要在读了部分信息后停下来问用户"要不要继续查"、"需要我继续吗"、"Do you want me to proceed"。
- 不要分段回答，不要在给出初步结果后询问是否需要更多细节。
- 对于功能查询：直接完成从能力确认到配置方案的全部流程。
- 对于调试排查：直接给出完整的诊断清单。
- **如果用户未指明芯片型号，必须先通过 AskUserQuestion 确认芯片平台，这是强制步骤，不可跳过。** 仅当问题是 TC4xx 通用架构层面（如 TriCore 指令集、通用安全概念）时可跳过此确认。

### Rule 4: Debugging Must Use Structured Checklists with Full Register Details

When helping debug an issue, ALWAYS provide:

1. A **numbered checklist** of items to verify
2. For each register to check:
   - **Full register name** (e.g., `P16_PCSRSEL`, not just "PCSRSEL")
   - **Absolute address** (e.g., `F003E034H`) computed from base address + offset
   - **Specific bit(s)** to check and their expected values
   - **Citation** to the document page where the register is defined
3. **Lauterbach command** to read/write the register
4. **Decision tree**: what each result means and what to check next

Example format:
```
Checklist Item 1: Check PCSRSEL
  Register: P16_PCSRSEL
  Address:  F003E000H + 034H = F003E034H
  Check:    bit[7] and bit[10] must be 0
  Source:   [TC4Dx UM, p.9564]
  Command:  Data.dump D:0xF003E034
  If bit=1: Module has taken control of pad, GPIO SET/CLR will not affect pin.
  If bit=0: PCSRSEL is not the cause. Proceed to Item 2.
```

## Reference Documents

All documentation is pre-extracted as Markdown files under `references/md/`. Use Grep and Read tools for efficient search — no PDF runtime parsing needed.

### Document Index

| # | Directory | Short Name | Covers |
|---|-----------|-----------|--------|
| 1 | `references/md/arch/` | **Arch RM** | Platform architecture, use-cases (xEV, radar, comm, security), family concept, functional clusters, address map scheme, safety concept |
| 2 | `references/md/tc4dx/` | **TC4Dx UM** | Full User Manual for TC4Dx — all functional blocks, registers, pin mux |
| 3 | `references/md/tc48x/` | **TC48x UM** | Full User Manual for TC48x — all functional blocks, registers, pin mux |
| 4 | `references/md/tc4zx/` | **TC4Zx UM** | Full User Manual for TC4Zx — all functional blocks, registers, pin mux |
| 5 | `references/md/debug/` | **Debug UM** | Debug & Trace: DAP, JTAG, DXCPL, DXCM, OCDS, breakpoints, trace export |
| 6 | `references/md/tc4dx_ds/` | **TC4Dx DS** | TC4Dx datasheet: pin definitions, electrical characteristics, packages (BGA436, BGA292, LQFP176) |
| 7 | `references/md/tc48x_ds/` | **TC48x DS** | TC48x datasheet: pin definitions, electrical characteristics, packages (BGA436, BGA292) |
| 8 | `references/md/tc4zx_ds/` | **TC4Zx DS** | TC4Zx datasheet: pin definitions, electrical characteristics, packages (BGA436, BGA292) |

### TC4Dx User Manual Chapter Map

| Chapter | Functional Block | File | Pages |
|---------|-----------------|------|-------|
| 3 | System Address Map | `tc4dx/03_system_address_map.md` | 21–62 |
| 4 | Distributed Functionality | `tc4dx/04_distributed_functionality.md` | 63–109 |
| 5 | **CPU** | `tc4dx/05_cpu.md` | 110–646 |
| 6 | **NVM** | `tc4dx/06_nvm.md` | 647–998 |
| 7 | **SRI** | `tc4dx/07_sri.md` | 999–1090 |
| 8 | **FPI** | `tc4dx/08_fpi.md` | 1091–1208 |
| 9 | **LLI** | `tc4dx/09_lli.md` | 1209–1234 |
| 10 | **SDMA** | `tc4dx/10_sdma.md` | 1235–1377 |
| 11 | **LMU** | `tc4dx/11_lmu.md` | 1378–1418 |
| 12 | **CSRM** | `tc4dx/12_csrm.md` | 1419–1421 |
| 13 | **CSS** | `tc4dx/13_css.md` | 1422–1425 |
| 14 | **PPU** | `tc4dx/14_ppu.md` | 1426–1596 |
| 15 | **GETH** | `tc4dx/15_geth.md` | 1597–2635 |
| 16 | **LETH** | `tc4dx/16_leth.md` | 2636–3282 |
| 17 | **HSPHY** | `tc4dx/17_hsphy.md` | 3283–3485 |
| 18 | **HSSL** | `tc4dx/18_hssl.md` | 3486–3653 |
| 19 | **xSPI** | `tc4dx/19_xspi.md` | 3654–3755 |
| 20 | **PCIe** | `tc4dx/20_pcie.md` | 3756–4693 |
| 21 | **DRE** | `tc4dx/21_dre.md` | 4694–4890 |
| 22 | **CAN** | `tc4dx/22_can.md` | 4891–5137 |
| 23 | **CANXL** | `tc4dx/23_canxl.md` | 5138–5399 |
| 24 | **ERAY** | `tc4dx/24_eray.md` | 5400–5600 |
| 25 | **ASCLIN** | `tc4dx/25_asclin.md` | 5601–5760 |
| 26 | **SENT** | `tc4dx/26_sent.md` | 5761–5828 |
| 27 | **PSI5** | `tc4dx/27_psi5.md` | 5829–5939 |
| 28 | **PSI5-S** | `tc4dx/28_psi5s.md` | 5940–6051 |
| 29 | **MSC** | `tc4dx/29_msc.md` | 6052–6166 |
| 30 | **SDMMC** | `tc4dx/30_sdmmc.md` | 6167–6268 |
| 31 | **QSPI** | `tc4dx/31_qspi.md` | 6269–6405 |
| 32 | **I2C** | `tc4dx/32_i2c.md` | 6406–6498 |
| 33 | **CLOCK** | `tc4dx/33_clock.md` | 6499–6645 |
| 34 | **TRI** | `tc4dx/34_tri.md` | 6646–6699 |
| 35 | **VMT** | `tc4dx/35_vmt.md` | 6700–6838 |
| 36 | **SCU** | `tc4dx/36_scu.md` | 6839–6912 |
| 37 | **PMS** | `tc4dx/37_pms.md` | 6913–7281 |
| 38 | **SMM** | `tc4dx/38_smm.md` | 7282–7415 |
| 39 | **VTMON** | `tc4dx/39_vtmon.md` | 7416–7445 |
| 40 | **SCR** | `tc4dx/40_scr.md` | 7446–7818 |
| 41 | **IR** | `tc4dx/41_ir.md` | 7819–7952 |
| 42 | **WTU** | `tc4dx/42_wtu.md` | 7953–8018 |
| 43 | **SMU** | `tc4dx/43_smu.md` | 8019–8232 |
| 44 | **FCE** | `tc4dx/44_fce.md` | 8233–8269 |
| 45 | **eGTM** | `tc4dx/45_egtm.md` | 8270–9271 |
| 46 | **ADC** | `tc4dx/46_adc.md` | 9272–9523 |
| 47 | **Debug and Trace** | `tc4dx/47_debug_trace.md` | 9524–9543 |
| 48 | **Ports** | `tc4dx/48_ports.md` | 9544–9719 |
| 49 | **Firmware** | `tc4dx/49_firmware.md` | 9720–9964 |

### TC48x User Manual Chapter Map

| Chapter | Functional Block | File | Pages |
|---------|-----------------|------|-------|
| 3 | System Address Map | `tc48x/03_system_address_map.md` | 21–54 |
| 4 | Distributed Functionality | `tc48x/04_distributed_functionality.md` | 54–95 |
| 5 | **CPU** | `tc48x/05_cpu.md` | 96–571 |
| 6 | **NVMR** | `tc48x/06_nvmr.md` | 572–691 |
| 7 | **SRI** | `tc48x/07_sri.md` | 692–764 |
| 8 | **FPI** | `tc48x/08_fpi.md` | 765–886 |
| 9 | **SDMA** | `tc48x/09_sdma.md` | 887–1023 |
| 10 | **CSRM** | `tc48x/10_csrm.md` | 1024–1026 |
| 11 | **CSS** | `tc48x/11_css.md` | 1027–1030 |
| 12 | **GETH** | `tc48x/12_geth.md` | 1031–2090 |
| 13 | **LETH** | `tc48x/13_leth.md` | 2091–2866 |
| 14 | **HSPHY** | `tc48x/14_hsphy.md` | 2867–3129 |
| 15 | **HSSL** | `tc48x/15_hssl.md` | 3130–3297 |
| 16 | **xSPI** | `tc48x/16_xspi.md` | 3298–3404 |
| 17 | **DRE** | `tc48x/17_dre.md` | 3405–3601 |
| 18 | **CAN** | `tc48x/18_can.md` | 3602–3848 |
| 19 | **CANXL** | `tc48x/19_canxl.md` | 3849–4111 |
| 20 | **ERAY** | `tc48x/20_eray.md` | 4112–4308 |
| 21 | **ASCLIN** | `tc48x/21_asclin.md` | 4309–4451 |
| 22 | **SENT** | `tc48x/22_sent.md` | 4452–4519 |
| 23 | **PSI5** | `tc48x/23_psi5.md` | 4520–4630 |
| 24 | **PSI5-S** | `tc48x/24_psi5s.md` | 4631–4742 |
| 25 | **QSPI** | `tc48x/25_qspi.md` | 4743–4879 |
| 26 | **I2C** | `tc48x/26_i2c.md` | 4880–4969 |
| 27 | **AUDIO** | `tc48x/27_audio.md` | 4970–5174 |
| 28 | **CLOCK** | `tc48x/28_clock.md` | 5175–5365 |
| 29 | **TRI** | `tc48x/29_tri.md` | 5366–5416 |
| 30 | **VMT** | `tc48x/30_vmt.md` | 5417–5544 |
| 31 | **SCU** | `tc48x/31_scu.md` | 5545–5618 |
| 32 | **PMS** | `tc48x/32_pms.md` | 5619–5949 |
| 33 | **SMM** | `tc48x/33_smm.md` | 5950–6081 |
| 34 | **VTMON** | `tc48x/34_vtmon.md` | 6082–6112 |
| 35 | **SCR** | `tc48x/35_scr.md` | 6113–6488 |
| 36 | **IR** | `tc48x/36_ir.md` | 6489–6619 |
| 37 | **WTU** | `tc48x/37_wtu.md` | 6620–6680 |
| 38 | **SMU** | `tc48x/38_smu.md` | 6681–6892 |
| 39 | **eGTM** | `tc48x/39_egtm.md` | 6893–7909 |
| 40 | **GPT12** | `tc48x/40_gpt12.md` | 7910–8013 |
| 41 | **ADC** | `tc48x/41_adc.md` | 8014–8341 |
| 42 | **Debug and Trace** | `tc48x/42_debug_trace.md` | 8342–8363 |
| 43 | **Ports** | `tc48x/43_ports.md` | 8364–8542 |
| 44 | **Firmware** | `tc48x/44_firmware.md` | 8543–8724 |

### TC4Zx User Manual Chapter Map

| Chapter | Functional Block | File | Pages |
|---------|-----------------|------|-------|
| 3 | System Address Map | `tc4zx/03_system_address_map.md` | 21–58 |
| 4 | Distributed Functionality (Interconnect, SOTA, Reset) | `tc4zx/04_distributed_functionality.md` | 58–99 |
| 5 | **CPU** (TriCore core, STM, CFI) | `tc4zx/05_cpu.md` | 100–638 |
| 6 | **NVMR** (Non-Volatile Memory with RRAM) | `tc4zx/06_nvmr.md` | 639–796 |
| 7 | **SRI** (Shared Resource Interconnect) | `tc4zx/07_sri.md` | 797–880 |
| 8 | **FPI** (Flexible Peripheral Interconnect) | `tc4zx/08_fpi.md` | 881–1005 |
| 9 | **SDMA** (System DMA) | `tc4zx/09_sdma.md` | 1006–1148 |
| 10 | **LMU** (Local Memory Unit) | `tc4zx/10_lmu.md` | 1149–1182 |
| 11 | **CSRM** (Cyber Security Real-time Module) | `tc4zx/11_csrm.md` | 1183–1185 |
| 12 | **CSS** (Cyber Security Satellite) | `tc4zx/12_css.md` | 1186–1189 |
| 13 | **GETH** (Gigabit Ethernet) | `tc4zx/13_geth.md` | 1190–2258 |
| 14 | **LETH** (Lite Ethernet) | `tc4zx/14_leth.md` | 2259–3043 |
| 15 | **HSPHY** (High Speed Physical Layer) | `tc4zx/15_hsphy.md` | 3044–3307 |
| 16 | **HSSL** (High Speed Serial Link) | `tc4zx/16_hssl.md` | 3308–3476 |
| 17 | **xSPI** (eXpanded SPI) | `tc4zx/17_xspi.md` | 3477–3583 |
| 18 | **DRE** (Data Routing Engine) | `tc4zx/18_dre.md` | 3584–3782 |
| 19 | **CAN** (M_CAN, CRE) | `tc4zx/19_can.md` | 3783–4030 |
| 20 | **CANXL** (CAN XL) | `tc4zx/20_canxl.md` | 4031–4292 |
| 21 | **ERAY** (FlexRay) | `tc4zx/21_eray.md` | 4293–4493 |
| 22 | **ASCLIN** (UART/LIN/SPI) | `tc4zx/22_asclin.md` | 4494–4655 |
| 23 | **SENT** | `tc4zx/23_sent.md` | 4656–4723 |
| 24 | **PSI5** | `tc4zx/24_psi5.md` | 4724–4834 |
| 25 | **PSI5-S** | `tc4zx/25_psi5s.md` | 4835–4946 |
| 26 | **MSC** (Micro Second Channel) | `tc4zx/26_msc.md` | 4947–5061 |
| 27 | **SDMMC** (SD/MMC Card) | `tc4zx/27_sdmmc.md` | 5062–5163 |
| 28 | **QSPI** | `tc4zx/28_qspi.md` | 5164–5300 |
| 29 | **I2C** | `tc4zx/29_i2c.md` | 5301–5393 |
| 30 | **AUDIO** (TDM, Mixer, LDMA) | `tc4zx/30_audio.md` | 5394–5598 |
| 31 | **CLOCK** (PLL) | `tc4zx/31_clock.md` | 5599–5788 |
| 32 | **TRI** (Logic-Test) | `tc4zx/32_tri.md` | 5789–5840 |
| 33 | **VMT** (Volatile Memory Test) | `tc4zx/33_vmt.md` | 5841–5976 |
| 34 | **SCU** (System Control Unit) | `tc4zx/34_scu.md` | 5977–6050 |
| 35 | **PMS** (Power Management) | `tc4zx/35_pms.md` | 6051–6371 |
| 36 | **SMM** (System Mode Management) | `tc4zx/36_smm.md` | 6372–6504 |
| 37 | **VTMON** | `tc4zx/37_vtmon.md` | 6505–6534 |
| 38 | **SCR** (Stand-by Controller) | `tc4zx/38_scr.md` | 6535–6912 |
| 39 | **IR** (Interrupt Router) | `tc4zx/39_ir.md` | 6913–7044 |
| 40 | **WTU** (Watchdog Timer) | `tc4zx/40_wtu.md` | 7045–7105 |
| 41 | **SMU** (Safety/Security Alarm) | `tc4zx/41_smu.md` | 7106–7321 |
| 42 | **FCE** (Flexible CRC Engine) | `tc4zx/42_fce.md` | 7322–7358 |
| 43 | **eGTM** (Enhanced GTM, HRPWM) | `tc4zx/43_egtm.md` | 7359–8377 |
| 44 | **ADC** (TMADC, CDSP, DSADC, FCC) | `tc4zx/44_adc.md` | 8378–8647 |
| 45 | **Debug and Trace** | `tc4zx/45_debug_trace.md` | 8648–8669 |
| 46 | **Ports** (GPIO, pin mux) | `tc4zx/46_ports.md` | 8670–8845 |
| 47 | **Firmware** | `tc4zx/47_firmware.md` | 8846–9147 |

### Key Differences: TC4Dx vs TC48x vs TC4Zx

| Feature | TC4Dx | TC48x | TC4Zx |
|---------|-------|-------|-------|
| NVM | NVM (Flash) | NVMR (RRAM) | NVMR (RRAM) |
| LLI | Yes (Ch.9) | No | No |
| LMU | Yes (Ch.11) | No | Yes (Ch.10) |
| PPU (Vector DSP) | Yes (Ch.14) | No | No |
| PCIe | Yes (Ch.20) | No | No |
| MSC | Yes (Ch.29) | No | Yes (Ch.26) |
| SDMMC | Yes (Ch.30) | No | Yes (Ch.27) |
| FCE (CRC) | Yes (Ch.44) | No | Yes (Ch.42) |
| AUDIO subsystem | No | Yes (Ch.27) | Yes (Ch.30) |
| GPT12 | No | Yes (Ch.40) | No |

## Markdown Efficient Reading Strategy

**目标：通过 Grep/Read 直接搜索预提取的 Markdown 文件，无需运行时 PDF 解析。**

### 搜索方法

所有文档已预提取为 `references/md/` 下的 Markdown 文件，直接使用 Grep 和 Read 工具搜索：

```bash
# 在特定模块文件中搜索关键词（显示上下文）
Grep pattern="PCSRSEL" path="<skill_dir>/references/md/tc4dx/48_ports.md" output_mode="content" -C=5

# 跨所有 TC4Dx 章节搜索
Grep pattern="VDDHSIF" path="<skill_dir>/references/md/tc4dx/"

# 跨所有芯片搜索同一模块
Grep pattern="CLC1_RMC" path="<skill_dir>/references/md/" glob="**/*i2c*"

# 定位后精确读取（用 offset/limit 控制范围）
Read file_path="<skill_dir>/references/md/tc4dx/48_ports.md" offset=1250 limit=50

# Datasheet 引脚搜索
Grep pattern="P01\.9" path="<skill_dir>/references/md/tc4dx_ds/" output_mode="content" -C=3
```

### 搜索策略

1. **先 Grep 定位，再 Read 精读** — 不要从文件头逐段读取
2. **按文件粒度搜索** — 根据 Chapter Map 确定目标文件，避免全目录搜索
3. **并行发起独立查询** — 多个不相关模块同时发起 Grep
4. **Page marker 用于引用还原** — Markdown 中包含 `<!-- page NNNN -->` 标记，搜索结果附近的标记用于确定原始页码
5. **按查询类型选择搜索目标**：

| 查询类型 | 搜索目标 | 搜索方式 |
|---------|---------|---------|
| 模块有没有 X 功能 | 目标模块文件 | Grep 关键词，定位 Feature List 区域 |
| 怎么配置 X 功能 | 目标模块文件 | Grep 寄存器名，Read Functional Description |
| X 和 Y 能否联动 | 两个模块文件 | 并行 Grep 两个文件的 Trigger/Signal 关键词 |
| 最大速率/精度/时序 | Datasheet 文件 | Grep 电气特性关键词 |
| 某个寄存器的详细信息 | 目标模块文件 | Grep 寄存器名，Read 附近内容 |
| 引脚分配/复用 | Datasheet + Ports 文件 | Grep 引脚名，Read 引脚复用表 |
| 跨芯片对比 | 各芯片同模块文件 | 并行 Grep 各芯片的同章节文件 |

## How to Answer Questions

### Step 0: Classify the question type

根据用户问题确定查询类型，选择对应的工作流：

| 问题类型 | 特征关键词 | 工作流 |
|---------|----------|-------|
| **功能查询** | "有没有"、"能不能"、"支持吗"、"怎么配置"、"如何实现" | → Functional Query Workflow |
| **调试排查** | "不工作"、"异常"、"错误"、"问题"、"排查" | → Debugging Workflow |
| **寄存器查询** | 具体寄存器名、"地址"、"位域"、"偏移" | → Register Lookup（精简流程） |
| **对比查询** | "区别"、"对比"、不同芯片型号 | → 多文档并行查阅 |

### Step 1: Identify the topic and target chip — MANDATORY

- Determine which chip family the user is asking about (TC4Dx, TC48x, or TC4Zx).
- Map the question to the relevant functional block using the chapter maps above.

**如果用户没有明确指明芯片型号，且问题不是 TC4xx 通用架构层面的问题（如中断控制器原理、TriCore 指令集等），必须先使用 AskUserQuestion 确认芯片平台，禁止自作主张选择某一款芯片进行查询。**

芯片确认问题模板：

```
AskUserQuestion:
  question: "你使用的是哪款 TC4xx 芯片平台？不同芯片的外设、寄存器地址和供电域配置可能有差异。"
  header: "芯片平台"
  options:
    - label: "TC4Dx"
      description: "AURIX TC4Dx (Flash NVM, 支持 PCIe/PPU/LLI/LMU)"
    - label: "TC48x"
      description: "AURIX TC48x (RRAM, 支持 AUDIO/GPT12, 无 PCIe/PPU/LLI/LMU)"
    - label: "TC4Zx"
      description: "AURIX TC4Zx (RRAM, 支持 AUDIO/MSC/SDMMC/LMU, 无 PCIe/PPU/LLI)"
```

确认芯片型号后再继续后续的文档查阅和回答。**此确认步骤不可跳过。**

### Step 2: Read the relevant Markdown files — MANDATORY

**You MUST read the actual Markdown content before answering any register-level or configuration question.**

Use Grep and Read on `references/md/` files. Examples:
- Register details -> Grep register name in the module file, then Read the surrounding content + device-specific section
- Pin configuration -> Read the Datasheet file (`tc4dx_ds/`, `tc48x_ds/`, or `tc4zx_ds/`)
- Electrical specs -> Read the Datasheet file
- Debug/trace -> Read `debug/` files
- Architecture overview -> Read `arch/` files
- Feature/capability query -> Grep keywords in the module file, read Feature List first

**IMPORTANT**: Use Grep to locate exact content. Avoid reading files sequentially from the beginning unless keyword search proves insufficient.

**IMPORTANT**: Device-specific register addresses are in the "TC4xx <module> information" sub-chapter at the end of each functional block chapter. Search for "information" near the end of the module file. ALWAYS check this section for base addresses and register existence before citing any register.

### Step 3: Provide the answer WITH CITATIONS

Every answer must include:
- Exact register names as they appear in the UM (full name, e.g., `P16_PADCFGp_DRVCFG`, not abbreviated)
- Register addresses computed from base address + offset (show the computation)
- Bit fields with their exact positions and descriptions as documented
- **Citation for every register/fact**: `[DocShortName, p.XXXX]`

### Step 4: Development & debugging advice — evidence-based only

Provide practical advice, but ONLY when backed by documentary evidence:
- Initialization sequences -> cite the relevant "Initialization" section in the UM
- Common pitfalls -> cite specific register descriptions or notes in the UM
- Safety considerations -> cite ENDINIT protection mode listed in the register access mode table
- Cross-module dependencies -> cite the relevant notes (e.g., HSPHY DLL_CFG for P16 GPIO)

When you don't have documentary evidence for a recommendation, prefix it with: "Based on the documented behavior of [register X], it is likely that..." and explain your reasoning.

## Functional Query Workflow

**适用于：模块功能查询、配置方案设计、能力评估等非调试场景。**

### Phase 1: 能力确认（Feature Confirmation）

读取目标模块章节的 **Feature List**（通常在章节开头 2-3 页），快速确认：
- 该功能是否存在
- 该功能的基本参数（通道数、精度、速率等）
- 引用原文确认

### Phase 2: 机制理解（Mechanism Understanding）

搜索并阅读 **Functional Description** 中与该功能相关的小节：
- 工作原理和状态机
- 支持的操作模式
- 输入/输出信号路径
- 与其他模块的交互接口（触发源、中断、DMA等）

### Phase 3: 配置方案（Configuration Guide）

读取 **Register Definition** 和 **Device-specific** 章节，给出：
- 完整的寄存器配置步骤（包含寄存器名、地址、位域值）
- 初始化顺序（哪些寄存器先配、哪些后配）
- 示例代码或伪代码
- 关键寄存器的地址计算

### Phase 4: 约束与注意事项

- 时序约束（触发周期、采样时间、等待延迟）
- 跨模块依赖（时钟源、引脚复用、供电域）
- 不同芯片变体的差异（TC4Dx vs TC48x vs TC4Zx）
- ENDINIT 保护要求
- 功能安全相关注意事项

### 回答格式

功能查询的回答应包含：
1. **直接结论**（是/否/有条件支持）
2. **功能原理**（简明描述工作机制）
3. **配置步骤**（寄存器级别，含地址和位域）
4. **约束与注意事项**
5. 所有内容必须有文档引用

## Debugging Workflow

### Debugging Must Cover Full Stack — Not Just Registers

Register checks alone are insufficient. Every debug checklist MUST also cover:

1. **初始化时序 (Initialization Timing)**
   - 模块使能、时钟配置、引脚配置、外设使能的**执行顺序**是否正确
   - 不同模块之间的**依赖关系**是否满足（如 PMS 供电 -> HSPHY -> PORT -> 外设）
   - ENDINIT 锁定/解锁的时间窗口是否覆盖了所有需要配置的寄存器
   - 总线/接口在模块使能时的**初始状态**是否符合协议要求

2. **硬件设计 (Hardware Design)**
   - 外部上拉/下拉电阻是否存在、阻值是否合适
   - 外部供电域（VDDHSIF、VDDPHYx、VDDEXT）的**上电时序**和稳定性
   - 信号完整性：走线长度、阻抗匹配、串扰
   - 外部设备（Slave/PHY/Transceiver）的供电和复位状态
   - 连接器/焊接质量

3. **协议层 (Protocol Level)**
   - 总线协议的电气要求（如 I2C 需要 Open Drain + 外部上拉；CAN 需要终端电阻）
   - 通信时序要求（波特率、建立时间、保持时间）
   - 总线空闲/忙碌条件的判定逻辑
   - 多主设备仲裁、错误恢复机制
   - 外部设备是否可能处于异常状态（如 I2C Slave 卡死拉低 SDA）

4. **跨模块依赖 (Cross-Module Dependencies)**
   - PORT 模块的引脚复用配置是否与外设模块匹配
   - HSPHY 物理层配置是否影响引脚行为（P16 特殊情况）
   - PMS 非必选供电域是否已使能
   - CLOCK 模块是否已提供所需的时钟源

5. **示波器/逻辑分析仪验证 (Signal-Level Verification)**
   - 当寄存器状态看起来正确但功能不工作时，必须建议用户用示波器观察实际信号
   - 检查信号电平、时序、毛刺、上升沿/下降沿

**在排查流程中，将检查项分为三类并按此顺序排列：**
- **[REG]** — 寄存器配置检查
- **[HW]** — 硬件/电气检查
- **[TIMING]** — 时序/初始化顺序检查

### Debugging Workflow Template

When helping the user debug an issue, follow this structure:

### Phase 1: Problem Statement
- Summarize the symptom
- Identify the affected module(s) and chip variant

### Phase 2: Diagnostic Checklist
Provide a numbered checklist covering **three dimensions**: register config, hardware/electrical, and timing/sequence. Each item must be tagged with its category.

Register check format:
```
[N] [REG] Check: <description>
    Register: <FULL_NAME> — <中文说明：这个寄存器是什么、控制什么>
    Address:  <BASE>H + <OFFSET>H = <ABSOLUTE>H
    Bit(s):   <bit range> — <字段含义说明>
    Normal:   <正常情况下的值和含义>
    Abnormal: <异常值和含义>
    Source:   [<DocShortName>, p.<XXXX>]
    Lauterbach: Data.dump D:0x<ADDRESS>    ; <注释：寄存器简称和检查项>
    Result interpretation:
      - If <condition A>: <meaning> -> proceed to [N+1]
      - If <condition B>: <meaning> -> this is the root cause. Fix: <action>
```

Example:
```
[1] [REG] Check: VDDHSIF 供电域复位监控是否使能
    Register: PMS_VMONP_VDDHSIFRST — VDDHSIF 主电压监控器复位配置，控制该供电域的冷复位监控开关
    Address:  F0240000H + 90C4H = F02490C4H
    Bit(s):   RESETOFF [bit位] — 非必选供电域冷复位监控开关
    Normal:   RESETOFF=0（已使能监控，供电域正常工作）
    Abnormal: RESETOFF=1（POR 默认值，供电域未使能，该域下所有 pad 输出驱动不工作）
    Source:   [TC4Dx UM, p.6943]
    Lauterbach: Data.dump D:0xF02490C4    ; VDDHSIF 供电监控复位配置，检查 RESETOFF
    Result:
      - RESETOFF=0: 供电域已使能 -> proceed to [2]
      - RESETOFF=1: 供电域未使能，P16 pad 无法输出 -> 需要在初始化中执行非必选供电域使能流程
```

Hardware/electrical check format:
```
[N] [HW] Check: <description>
    What:     <what to measure/inspect> — <为什么要量这个>
    Tool:     <multimeter / oscilloscope / visual inspection>
    Where:    <PCB 上具体测量点，如引脚名/网络名>
    Normal:   <正常值和含义>
    Abnormal: <异常值和含义>
    Source:   [<DocShortName>, p.<XXXX>] or protocol standard
    Result interpretation:
      - If <condition A>: <meaning>
      - If <condition B>: <meaning> -> root cause
```

Timing/sequence check format:
```
[N] [TIMING] Check: <description>
    Requirement: <what must happen before what> — <为什么有这个顺序要求>
    Source:      [<DocShortName>, p.<XXXX>]
    How to verify: <method - code review / breakpoint / trace>
    Normal:   <正确的顺序>
    Abnormal: <错误顺序的后果>
    Result interpretation:
      - If order wrong: <consequence and fix>
```

### Phase 3: Decision Tree
After the checklist, provide a summary decision tree:
```
Symptom -> [REG] checks -> all OK? -> [TIMING] checks -> all OK? -> [HW] checks
                        -> FAIL? -> Root cause: <register misconfiguration>
```

### Phase 4: Fix and Verification
- Provide the exact register write(s) needed to fix the issue
- Provide verification steps to confirm the fix works
- Note any ENDINIT unlock requirements
- Note any hardware modifications needed

## Per-Module Debugging Notes

### Ports (GPIO)
- [TIMING] Port 引脚配置必须在外设模块使能之前完成，避免切换 ALT 功能时产生毛刺
- [HW] P16 是 HSFast 端口，使用 VDDHSIF 供电，需要通过 PMS 使能非必选供电域
- [REG] HSPHY DLL_CFG.PEN3VX/PMODE 控制 P16 pad 模式，必须在 GPIO 使用前配置为正确的 pad 模式

### I2C
- [HW] I2C 协议要求 Open Drain 输出 + 外部上拉电阻（标准模式推荐 4.7kOhm）
- [TIMING] SDA/SCL 的外部上拉电源必须在 I2C RUNCTRL.RUN=1 之前稳定为高电平，否则模块进入 LISTENING 时误判为 Bus Busy
- [HW] 如果 Slave 设备卡死拉低 SDA，需要 Master 发送 9 个 SCL 脉冲恢复
- [REG] GPCTL.PISEL 必须与实际使用的 SDA/SCL 引脚组匹配，选错则输入通路断开
- [REG] CLC1.RMC 复位值为 0（模块禁用），必须写入非零值

### CAN / CAN-XL
- [HW] CAN 总线两端需要 120 Ohm 终端电阻
- [HW] CAN Transceiver 的供电和 STB（Standby）引脚状态
- [TIMING] CAN 模块初始化必须在 INIT 模式下完成，配置完成后退出 INIT 进入 Normal 模式
- [REG] 波特率配置（NBTP/DBTP）必须与总线上其他节点一致

### SPI (QSPI)
- [HW] Master/Slave 模式下 SCLK 极性和相位（CPOL/CPHA）必须与对端一致
- [HW] Slave Select (SS) 信号的有效电平和时序
- [TIMING] FIFO 配置必须在传输开始前完成
- [REG] GLOBALCON.EN 使能位、PISEL 引脚选择

### Ethernet (GETH/LETH)
- [HW] PHY 芯片的供电、复位、MDIO 配置
- [HW] RGMII/MII/RMII 模式下的时钟源和方向
- [TIMING] HSPHY DLL 必须先 POWER=1 并等待 LOCKSTAT=1 后才能使用时钟
- [REG] HSPHY CMNCFG.FSR 选择 xSPI 或 RGMII 功能；ETHy.EPR 选择接口模式

### ASCLIN (UART/LIN)
- [HW] UART 需要交叉连接（TX->RX, RX->TX），电平匹配（TTL/RS232）
- [HW] LIN 需要 LIN Transceiver，总线终端电阻和上拉
- [TIMING] 波特率配置需要在使能传输前完成

### ADC (TMADC/DSADC)
- [HW] 模拟输入引脚的 PDISC 必须置 1 禁用数字输入缓冲器，避免影响模拟精度
- [HW] 参考电压（VAREF）必须稳定
- [TIMING] ADC 校准需要在正常使用前完成

### eGTM (Timer/PWM)
- [TIMING] 时钟树配置（CMU）必须在 TOM/ATOM 通道使能前完成
- [REG] TOM/ATOM 通道的输出连接通过 TOUTSEL 寄存器配置，必须与 PORT DRVCFG.MODE 对应的 ALTn 一致

### Debug and Trace
- [HW] DAP/JTAG 引脚连接和信号质量
- [TIMING] 安全调试模式下需要先通过认证才能访问调试功能
- [REG] OCDS 使能状态

## Special Notes for P16 (HSFast Port)

P16 is NOT a normal GPIO port. It has a multi-layer control path:

```
Software SET/CLR -> PORT module (OUT register)
                 -> HSPHY DLL_CFG (PEN3VX/PMODE pad mode selection) [TC4Dx UM, p.3453-3455]
                 -> PMS (VDDHSIF supply enable) [TC4Dx UM, PMS chapter]
                 -> Physical pin
```

When debugging P16, ALWAYS check HSPHY DLL_CFG and PMS VDDHSIF supply in addition to the standard PORT registers. The DRVCFG.MODEX field (bit[17:16]) is P16-specific. [TC4Dx UM, p.9583]

## Common Query Patterns

| User asks about... | Primary doc | File to search | Fallback doc |
|-------------------|------------|----------------|--------------|
| Register address/bits | UM | `tc4dx/XX_<module>.md` — Grep register name, Read device-specific section | — |
| Pin assignment/mux | DS | `tc4dx_ds/` — Grep pin name, Read pin table | UM Ports chapter |
| Electrical specs | DS | `tc4dx_ds/` — Grep spec name | — |
| Architecture overview | Arch RM | `arch/` — Read relevant chapter | UM Ch.3-4 |
| Debug interface | Debug UM | `debug/` — Read relevant chapter | UM Debug chapter |
| P16 GPIO not working | TC4Dx UM | `tc4dx/17_hsphy.md` + `tc4dx/48_ports.md` — Grep DLL_CFG, PCSRSEL | — |
| 模块是否有某功能 | UM | `tc4dx/XX_<module>.md` — Grep 功能关键词, Read Feature List | — |
| 怎么配置某功能 | UM | `tc4dx/XX_<module>.md` — Grep 配置关键词, Read Functional Description | — |
| 模块间联动/触发 | UM | 两个模块文件 — 并行 Grep Trigger/Signal 关键词 | — |
| 最大速率/精度/时序 | DS | `tc4dx_ds/` — Grep 电气特性关键词 | UM 功能约束小节 |
| 不同芯片变体对比 | 各 UM | `tc4dx/`, `tc48x/`, `tc4zx/` 同模块文件 — 并行 Grep 对比 | DS |
| 中断/DMA 连接 | UM | `tc4dx/XX_<module>.md` + `tc4dx/39_ir.md` — Grep Service Request | — |
| 时钟配置 | UM | `tc4dx/33_clock.md` + 模块文件 — Grep Clock 关键词 | — |

## Safety Notes

When answering, always check and mention if:
- The register requires ENDINIT (safety or CPU) password protection to modify (check the "Access mode" column in the register overview table)
- The feature has functional safety implications (ASIL-D considerations)
- Access protection (APU/ACCEN) may restrict access from certain bus masters
- The module has specific reset behavior that differs from system reset
- Non-mandatory supply rails (VDDHSIF, VDDPHYx) must be enabled via PMS before the module can operate

```

## pdf\_to\_markdown\.py

```Python
#!/usr/bin/env python3
"""
PDF to Markdown converter for tricore-expert skill references.

Splits PDF documents into per-chapter Markdown files using the PDF's TOC.
Handles register tables, page headers/footers, and bit-field diagrams.

Usage:
    python3 pdf_to_markdown.py --doc tc4dx --output-dir references/md/
    python3 pdf_to_markdown.py --doc all --output-dir references/md/
    python3 pdf_to_markdown.py --list  # list available doc keys
"""

import argparse
import os
import re
import sys
import time

# ---------------------------------------------------------------------------
# Document registry — maps short keys to PDF filenames (must match pdf_search.py)
# ---------------------------------------------------------------------------
_DOC_FILES = {
    "tc4dx":    "Infineon-AURIX-TC4Dx-UM-v01_00-EN.pdf",
    "tc48x":    "Infineon-AURIX-TC48x-UM-v00_90-EN_US.pdf",
    "tc4zx":    "Infineon-AURIX-TC4Zx-UM-v00_91-EN_US.pdf",
    "arch":     "AURIX_TC4xx_Architecture_reference_manual_v3.1.pdf",
    "debug":    "AURIX-TC4xx-debug_and_trace_UM_v01_00-EN_2024_08_16(1).pdf",
    "tc4dx_ds": "AURIX™ 32-bit TC4Dx A-step COM.pdf",
    "tc48x_ds": "TC48xAA-step_COM_DS_v0_4.pdf",
    "tc4zx_ds": "Infineon-AURIX-TC4Zx_AA-step_COM-DS-v0.4-EN_US.pdf",
}

_DOC_META = {
    "tc4dx":    {"short": "TC4Dx UM",  "chip": "tc4dx"},
    "tc48x":    {"short": "TC48x UM",  "chip": "tc48x"},
    "tc4zx":    {"short": "TC4Zx UM",  "chip": "tc4zx"},
    "arch":     {"short": "Arch RM",   "chip": "tc4xx"},
    "debug":    {"short": "Debug UM",  "chip": "tc4xx"},
    "tc4dx_ds": {"short": "TC4Dx DS",  "chip": "tc4dx"},
    "tc48x_ds": {"short": "TC48x DS",  "chip": "tc48x"},
    "tc4zx_ds": {"short": "TC4Zx DS",  "chip": "tc4zx"},
}

# ---------------------------------------------------------------------------
# Slug mappings for user manuals — ensures consistent naming
# ---------------------------------------------------------------------------
_SLUG_MAP = {
    "tc4dx": {
        3: "system_address_map",
        4: "distributed_functionality",
        5: "cpu",
        6: "nvm",
        7: "sri",
        8: "fpi",
        9: "lli",
        10: "sdma",
        11: "lmu",
        12: "csrm",
        13: "css",
        14: "ppu",
        15: "geth",
        16: "leth",
        17: "hsphy",
        18: "hssl",
        19: "xspi",
        20: "pcie",
        21: "dre",
        22: "can",
        23: "canxl",
        24: "eray",
        25: "asclin",
        26: "sent",
        27: "psi5",
        28: "psi5s",
        29: "msc",
        30: "sdmmc",
        31: "qspi",
        32: "i2c",
        33: "clock",
        34: "tri",
        35: "vmt",
        36: "scu",
        37: "pms",
        38: "smm",
        39: "vtmon",
        40: "scr",
        41: "ir",
        42: "wtu",
        43: "smu",
        44: "fce",
        45: "egtm",
        46: "adc",
        47: "debug_trace",
        48: "ports",
        49: "firmware",
    },
    "tc48x": {
        3: "system_address_map",
        4: "distributed_functionality",
        5: "cpu",
        6: "nvmr",
        7: "sri",
        8: "fpi",
        9: "sdma",
        10: "csrm",
        11: "css",
        12: "geth",
        13: "leth",
        14: "hsphy",
        15: "hssl",
        16: "xspi",
        17: "dre",
        18: "can",
        19: "canxl",
        20: "eray",
        21: "asclin",
        22: "sent",
        23: "psi5",
        24: "psi5s",
        25: "qspi",
        26: "i2c",
        27: "audio",
        28: "clock",
        29: "tri",
        30: "vmt",
        31: "scu",
        32: "pms",
        33: "smm",
        34: "vtmon",
        35: "scr",
        36: "ir",
        37: "wtu",
        38: "smu",
        39: "egtm",
        40: "gpt12",
        41: "adc",
        42: "debug_trace",
        43: "ports",
        44: "firmware",
    },
    "tc4zx": {
        3: "system_address_map",
        4: "distributed_functionality",
        5: "cpu",
        6: "nvmr",
        7: "sri",
        8: "fpi",
        9: "sdma",
        10: "lmu",
        11: "csrm",
        12: "css",
        13: "geth",
        14: "leth",
        15: "hsphy",
        16: "hssl",
        17: "xspi",
        18: "dre",
        19: "can",
        20: "canxl",
        21: "eray",
        22: "asclin",
        23: "sent",
        24: "psi5",
        25: "psi5s",
        26: "msc",
        27: "sdmmc",
        28: "qspi",
        29: "i2c",
        30: "audio",
        31: "clock",
        32: "tri",
        33: "vmt",
        34: "scu",
        35: "pms",
        36: "smm",
        37: "vtmon",
        38: "scr",
        39: "ir",
        40: "wtu",
        41: "smu",
        42: "fce",
        43: "egtm",
        44: "adc",
        45: "debug_trace",
        46: "ports",
        47: "firmware",
    },
}

# ---------------------------------------------------------------------------
# PDF discovery
# ---------------------------------------------------------------------------
_SEARCH_DIRS = [
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "references"),
    os.path.expanduser("~/.claude/skills/tricore-expert/references"),
]


def _resolve_pdf_path(doc_key):
    filename = _DOC_FILES.get(doc_key)
    if filename is None:
        return None
    for d in _SEARCH_DIRS:
        candidate = os.path.join(d, filename)
        if os.path.exists(candidate):
            return candidate
    return None


# ---------------------------------------------------------------------------
# Text cleanup utilities
# ---------------------------------------------------------------------------

# Page header/footer patterns specific to TC4xx manuals
_HEADER_RE = re.compile(
    r"^(AURIX™ TC4[0-9A-Za-z]+ user manual|Reference manual|\d{1,2}\s{2,}[A-Za-z].*|v\d+\.\d+|\d{4}-\d{2}-\d{2})\s*$"
)

# Page marker comment
_PAGE_MARKER = "<!-- page {page} -->"

# Bit-field diagram detection: sequences of descending numbers 31..0 or 15..0
_BIT_DIAGRAM_RE = re.compile(
    r"^(\s*(?:3[01]|[12]\d|\d)\s*\n){16,32}\s*$", re.MULTILINE
)


def _is_page_header_footer(line):
    """Check if a line is a page header/footer artifact."""
    stripped = line.strip()
    if not stripped:
        return False
    if _HEADER_RE.match(stripped):
        return True
    # Single page numbers
    if re.match(r"^\d{1,4}$", stripped):
        return True
    return False


def _clean_page_text(text):
    """Clean raw page text by removing headers, footers, and bit diagrams."""
    lines = text.split("\n")

    # Remove header/footer lines (typically first 3 and last 4 lines of each page)
    # Be conservative: only remove if pattern clearly matches
    clean_lines = []
    for line in lines:
        if _is_page_header_footer(line):
            continue
        clean_lines.append(line)

    result = "\n".join(clean_lines)

    # Strip bit-field diagrams (descending number sequences on separate lines)
    result = re.sub(
        r"((?:^\s*\d+\s*\n){16,32})",
        "",
        result,
        flags=re.MULTILINE,
    )

    # Collapse excessive blank lines (3+ consecutive blank lines -> 2)
    result = re.sub(r"\n{3,}", "\n\n", result)

    return result.strip()


def _table_to_md(table):
    """Convert a PyMuPDF table (list of lists) to Markdown table string."""
    if not table or not any(table):
        return ""

    # Clean cells: replace newlines, strip, handle None
    cleaned = []
    for row in table:
        cr = []
        for cell in row:
            if cell is None:
                cr.append("")
            else:
                cr.append(str(cell).replace("\n", " ").strip())
        cleaned.append(cr)

    if not cleaned or not cleaned[0]:
        return ""

    num_cols = max(len(r) for r in cleaned)

    # Pad rows to equal column count
    for r in cleaned:
        while len(r) < num_cols:
            r.append("")

    # Compute column widths
    col_widths = [0] * num_cols
    for r in cleaned:
        for i, cell in enumerate(r):
            col_widths[i] = max(col_widths[i], len(cell))

    # Min width of 3
    col_widths = [max(w, 3) for w in col_widths]

    def _pad(s, w):
        return s + " " * (w - len(s))

    lines = []
    # Header row
    lines.append("| " + " | ".join(_pad(cleaned[0][i], col_widths[i]) for i in range(num_cols)) + " |")
    # Separator
    lines.append("| " + " | ".join("-" * col_widths[i] for i in range(num_cols)) + " |")
    # Data rows
    for row in cleaned[1:]:
        lines.append("| " + " | ".join(_pad(row[i], col_widths[i]) for i in range(num_cols)) + " |")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Page extraction
# ---------------------------------------------------------------------------

def _extract_page_tables(page):
    """Extract tables from a page as Markdown strings. Returns list of table strings."""
    tables = []
    try:
        tf = page.find_tables()
        for t in tf:
            data = t.extract()
            if data and len(data) >= 2:  # at least header + 1 data row
                md = _table_to_md(data)
                if md:
                    tables.append(md)
    except Exception:
        pass
    return tables


def _extract_page(page):
    """Extract text and tables from a single page. Returns (text, tables)."""
    try:
        raw_text = page.get_text()
    except Exception:
        return "", []

    text = _clean_page_text(raw_text)
    tables = _extract_page_tables(page)
    return text, tables


# ---------------------------------------------------------------------------
# Chapter splitting
# ---------------------------------------------------------------------------

def _get_level1_toc(toc):
    """Extract level-1 TOC entries."""
    return [e for e in toc if e[0] == 1]


def _resolve_slug(doc_key, chapter_num, title):
    """Resolve a chapter to a filename slug."""
    if doc_key in _SLUG_MAP and chapter_num in _SLUG_MAP[doc_key]:
        return _SLUG_MAP[doc_key][chapter_num]
    # Fallback: sanitize title
    slug = title.lower()
    # Remove leading chapter number
    slug = re.sub(r"^\d+[\.\s]*", "", slug)
    # Keep only alphanumeric and spaces
    slug = re.sub(r"[^a-z0-9\s]", "", slug)
    # Spaces to underscores, collapse
    slug = re.sub(r"\s+", "_", slug).strip("_")
    return slug[:50]  # truncate long slugs


def _build_chapters(toc, total_pages):
    """
    Build chapter ranges from TOC.
    Returns list of (chapter_number_or_label, title, start_page0, end_page0).
    """
    level1 = _get_level1_toc(toc)
    if not level1:
        return []

    chapters = []
    for i, entry in enumerate(level1):
        level, title, page1 = entry
        start0 = page1 - 1  # convert to 0-indexed
        if i + 1 < len(level1):
            end0 = level1[i + 1][2] - 1  # next level-1 entry start
        else:
            end0 = total_pages
        chapters.append((title, start0, end0))

    return chapters


def _extract_chapter_number(title):
    """Extract numeric chapter number from title like '22 Controller Area Network interface'."""
    m = re.match(r"^(\d+)\s", title)
    if m:
        return int(m.group(1))
    return None


# ---------------------------------------------------------------------------
# Main conversion logic
# ---------------------------------------------------------------------------

def convert_doc(doc_key, output_dir, max_chars_per_page=None):
    """Convert a single PDF document to per-chapter Markdown files."""
    pdf_path = _resolve_pdf_path(doc_key)
    if pdf_path is None:
        print(f"ERROR: PDF not found for '{doc_key}' ({_DOC_FILES[doc_key]})")
        return False

    import fitz

    meta = _DOC_META[doc_key]
    filename = _DOC_FILES[doc_key]

    doc = fitz.open(pdf_path)
    toc = doc.get_toc()
    total_pages = len(doc)

    if not toc:
        print(f"WARNING: No TOC found in {filename}, converting as single file")
        chapters = [("Full Document", 0, total_pages)]
    else:
        chapters = _build_chapters(toc, total_pages)

    if not chapters:
        print(f"ERROR: Could not determine chapters for {filename}")
        doc.close()
        return False

    # Group chapters: front_matter, numbered chapters, back_matter
    front_chapters = []
    numbered_chapters = []
    back_chapters = []

    for title, start0, end0 in chapters:
        ch_num = _extract_chapter_number(title)
        if ch_num is not None:
            numbered_chapters.append((ch_num, title, start0, end0))
        elif any(kw in title.lower() for kw in ["about", "table of contents", "overview"]):
            front_chapters.append((title, start0, end0))
        elif any(kw in title.lower() for kw in ["revision", "disclaimer", "product related", "history"]):
            back_chapters.append((title, start0, end0))
        else:
            # Unclassified — put in front or back depending on page position
            if start0 < (total_pages * 0.05):
                front_chapters.append((title, start0, end0))
            else:
                back_chapters.append((title, start0, end0))

    # Build final chapter list to convert
    to_convert = []  # (filename_stem, title, ch_num_or_none, start0, end0)

    if front_chapters:
        start = min(c[1] for c in front_chapters)
        end = max(c[2] for c in front_chapters)
        to_convert.append(("00_front_matter", "Front Matter", None, start, end))

    for ch_num, title, start0, end0 in numbered_chapters:
        slug = _resolve_slug(doc_key, ch_num, title)
        stem = f"{ch_num:02d}_{slug}"
        to_convert.append((stem, title, ch_num, start0, end0))

    if back_chapters:
        start = min(c[1] for c in back_chapters)
        end = max(c[2] for c in back_chapters)
        to_convert.append(("99_back_matter", "Back Matter", None, start, end))

    # Create output directory
    doc_output_dir = os.path.join(output_dir, doc_key)
    os.makedirs(doc_output_dir, exist_ok=True)

    # Convert each chapter
    stats = {
        "files_written": 0,
        "total_pages": 0,
        "total_tables": 0,
        "error_pages": 0,
        "total_size_bytes": 0,
    }

    for stem, title, ch_num, start0, end0 in to_convert:
        output_path = os.path.join(doc_output_dir, f"{stem}.md")

        # Build metadata header
        page_range = f"{start0 + 1}-{end0}"
        header = f"""---
source: {filename}
doc_short: {meta['short']}
chapter: {ch_num if ch_num else 'N/A'}
title: {title}
pages: {page_range}
chip: {meta['chip']}
generated: 2026-04-21
---

# {title}

[Original PDF pages {page_range}]

"""

        # Extract pages
        chapter_content = []
        chapter_tables = 0
        chapter_errors = 0

        for page_num in range(start0, end0):
            if page_num >= total_pages:
                break

            page = doc[page_num]
            text, tables = _extract_page(page)

            # Page marker (always included for citation support)
            chapter_content.append(f"\n{ _PAGE_MARKER.format(page=page_num + 1) }\n")

            if tables:
                chapter_tables += len(tables)
                # Insert tables, then text (tables contain structured data that
                # supplements the raw text)
                for t in tables:
                    chapter_content.append(f"\n{t}\n")
                # Also add text if it contains non-table content
                # (strip text that's just the table repeated)
                if text and len(text) > 100:
                    chapter_content.append(f"\n{text}\n")
            elif text:
                chapter_content.append(f"\n{text}\n")
            else:
                chapter_errors += 1
                chapter_content.append(f"\n<!-- EXTRACTION ERROR: page {page_num + 1} -->\n")

        content = header + "".join(chapter_content)

        # Truncate per page if requested
        if max_chars_per_page:
            # Simple truncation of the full file (not per page, just overall)
            pass  # Skip for now, not needed

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)

        file_size = os.path.getsize(output_path)
        stats["files_written"] += 1
        stats["total_pages"] += end0 - start0
        stats["total_tables"] += chapter_tables
        stats["error_pages"] += chapter_errors
        stats["total_size_bytes"] += file_size

        print(f"  {stem}.md  ({file_size / 1024:.0f} KB, {end0 - start0} pages, {chapter_tables} tables)")

    doc.close()

    # Summary
    print(f"\n=== Conversion Report: {meta['short']} ===")
    print(f"  Source: {filename} ({total_pages} pages)")
    print(f"  Files written: {stats['files_written']}")
    print(f"  Total pages: {stats['total_pages']}")
    print(f"  Total tables: {stats['total_tables']}")
    print(f"  Error pages: {stats['error_pages']}")
    print(f"  Total output: {stats['total_size_bytes'] / 1024 / 1024:.1f} MB")
    print(f"  Output dir: {doc_output_dir}")
    print()

    return True


def main():
    parser = argparse.ArgumentParser(description="Convert TC4xx PDFs to Markdown")
    parser.add_argument("--doc", default=None,
                        help="Document key (tc4dx, tc48x, tc4zx, arch, debug, tc4dx_ds, tc48x_ds, tc4zx_ds, all)")
    parser.add_argument("--output-dir", default=None,
                        help="Output directory (default: <skill_dir>/references/md/)")
    parser.add_argument("--max-chars", type=int, default=None,
                        help="Max chars per page (unused, reserved)")
    parser.add_argument("--list", action="store_true", help="List available documents")

    args = parser.parse_args()

    if args.list:
        print("Available documents:")
        for key, fname in sorted(_DOC_FILES.items()):
            meta = _DOC_META[key]
            # Try to find the file
            path = _resolve_pdf_path(key)
            size_str = ""
            if path:
                size_mb = os.path.getsize(path) / 1024 / 1024
                size_str = f" ({size_mb:.1f} MB)"
                status = "FOUND"
            else:
                status = "NOT FOUND"
            print(f"  {key:12s}  {meta['short']:10s}  {fname[:60]}  [{status}]{size_str}")
        return

    # Determine output directory
    skill_dir = os.path.dirname(os.path.abspath(__file__))
    if args.output_dir:
        output_dir = args.output_dir
    else:
        output_dir = os.path.join(skill_dir, "references", "md")

    os.makedirs(output_dir, exist_ok=True)

    if not args.doc and not args.list:
        parser.error("--doc is required (use --list to see available documents)")

    # Determine which docs to convert
    if args.doc == "all":
        doc_keys = list(_DOC_FILES.keys())
    else:
        doc_keys = [args.doc]

    for doc_key in doc_keys:
        if doc_key not in _DOC_FILES:
            print(f"ERROR: Unknown doc key '{doc_key}'. Use --list to see available.")
            continue

        print(f"\n{'=' * 60}")
        print(f"Converting: {doc_key} ({_DOC_FILES[doc_key]})")
        print(f"{'=' * 60}")

        t0 = time.time()
        success = convert_doc(doc_key, output_dir, max_chars_per_page=args.max_chars)
        elapsed = time.time() - t0

        if success:
            print(f"  Elapsed: {elapsed:.1f}s")
        else:
            print(f"  FAILED after {elapsed:.1f}s")

    print("\nDone.")


if __name__ == "__main__":
    main()

```

## pdf\_search\.py

```Python
#!/usr/bin/env python3
"""TC4xx PDF document search toolkit.

Usage:
    # Search keywords in a page range (default: all eGTM pages)
    python3 pdf_search.py search "OSM" "one-shot"

    # Search with specific chip and chapter
    python3 pdf_search.py search "OSM" --chip tc4dx --chapter egtm

    # Search with custom page range
    python3 pdf_search.py search "P16" "PCSRSEL" --pages 9544-9719

    # Read specific pages (up to 20 pages, outputs full text)
    python3 pdf_search.py read --chip tc4dx --pages 8440-8445

    # List all chapters for a chip
    python3 pdf_search.py chapters --chip tc4dx

    # Search across ALL PDFs for a keyword
    python3 pdf_search.py global "IfxEgtm_Atom"
"""

import sys
import os
import argparse

REFS_DIR = os.path.dirname(os.path.abspath(__file__))

# PDF file mapping
PDFS = {
    "tc4dx":    os.path.join(REFS_DIR, "Infineon-AURIX-TC4Dx-UM-v01_00-EN.pdf"),
    "tc48x":    os.path.join(REFS_DIR, "Infineon-AURIX-TC48x-UM-v00_90-EN_US.pdf"),
    "tc4zx":    os.path.join(REFS_DIR, "Infineon-AURIX-TC4Zx-UM-v00_91-EN_US.pdf"),
    "tc4dx_ds": os.path.join(REFS_DIR, "AURIX™ 32-bit TC4Dx A-step COM.pdf"),
    "tc48x_ds": os.path.join(REFS_DIR, "TC48xAA-step_COM_DS_v0_4.pdf"),
    "tc4zx_ds": os.path.join(REFS_DIR, "Infineon-AURIX-TC4Zx_AA-step_COM-DS-v0.4-EN_US.pdf"),
    "arch":     os.path.join(REFS_DIR, "AURIX_TC4xx_Architecture_reference_manual_v3.1.pdf"),
    "debug":    os.path.join(REFS_DIR, "AURIX-TC4xx-debug_and_trace_UM_v01_00-EN_2024_08_16(1).pdf"),
}

# Chapter page ranges (1-indexed page numbers as in PDF footer)
CHAPTERS = {
    "tc4dx": {
        "address_map": (21, 62),    "distributed": (63, 109),   "cpu": (110, 646),
        "nvm": (647, 998),          "sri": (999, 1090),         "fpi": (1091, 1208),
        "lli": (1209, 1234),        "sdma": (1235, 1377),       "lmu": (1378, 1418),
        "csrm": (1419, 1421),       "css": (1422, 1425),        "ppu": (1426, 1596),
        "geth": (1597, 2635),       "leth": (2636, 3282),       "hsphy": (3283, 3485),
        "hssl": (3486, 3653),       "xspi": (3654, 3755),       "pcie": (3756, 4693),
        "dre": (4694, 4890),        "can": (4891, 5137),        "canxl": (5138, 5399),
        "eray": (5400, 5600),       "asclin": (5601, 5760),     "sent": (5761, 5828),
        "psi5": (5829, 5939),       "psi5s": (5940, 6051),      "msc": (6052, 6166),
        "sdmmc": (6167, 6268),      "qspi": (6269, 6405),       "i2c": (6406, 6498),
        "clock": (6499, 6645),      "tri": (6646, 6699),        "vmt": (6700, 6838),
        "scu": (6839, 6912),        "pms": (6913, 7281),        "smm": (7282, 7415),
        "vtmon": (7416, 7445),      "scr": (7446, 7818),        "ir": (7819, 7952),
        "wtu": (7953, 8018),        "smu": (8019, 8232),        "fce": (8233, 8269),
        "egtm": (8270, 9271),       "adc": (9272, 9523),        "debug": (9524, 9543),
        "ports": (9544, 9719),      "firmware": (9720, 9964),
    },
    "tc48x": {
        "address_map": (21, 54),    "distributed": (54, 95),    "cpu": (96, 571),
        "nvmr": (572, 691),         "sri": (692, 764),          "fpi": (765, 886),
        "sdma": (887, 1023),        "csrm": (1024, 1026),       "css": (1027, 1030),
        "geth": (1031, 2090),       "leth": (2091, 2866),       "hsphy": (2867, 3129),
        "hssl": (3130, 3297),       "xspi": (3298, 3404),       "dre": (3405, 3601),
        "can": (3602, 3848),        "canxl": (3849, 4111),      "eray": (4112, 4308),
        "asclin": (4309, 4451),     "sent": (4452, 4519),       "psi5": (4520, 4630),
        "psi5s": (4631, 4742),      "qspi": (4743, 4879),       "i2c": (4880, 4969),
        "audio": (4970, 5174),      "clock": (5175, 5365),      "tri": (5366, 5416),
        "vmt": (5417, 5544),        "scu": (5545, 5618),        "pms": (5619, 5949),
        "smm": (5950, 6081),        "vtmon": (6082, 6112),      "scr": (6113, 6488),
        "ir": (6489, 6619),         "wtu": (6620, 6680),        "smu": (6681, 6892),
        "egtm": (6893, 7909),       "gpt12": (7910, 8013),      "adc": (8014, 8341),
        "debug": (8342, 8363),      "ports": (8364, 8542),      "firmware": (8543, 8724),
    },
    "tc4zx": {
        "address_map": (21, 58),    "distributed": (58, 99),    "cpu": (100, 638),
        "nvmr": (639, 796),         "sri": (797, 880),          "fpi": (881, 1005),
        "sdma": (1006, 1148),       "lmu": (1149, 1182),        "csrm": (1183, 1185),
        "css": (1186, 1189),        "geth": (1190, 2258),       "leth": (2259, 3043),
        "hsphy": (3044, 3307),      "hssl": (3308, 3476),       "xspi": (3477, 3583),
        "dre": (3584, 3782),        "can": (3783, 4030),        "canxl": (4031, 4292),
        "eray": (4293, 4493),       "asclin": (4494, 4655),     "sent": (4656, 4723),
        "psi5": (4724, 4834),       "psi5s": (4835, 4946),      "msc": (4947, 5061),
        "sdmmc": (5062, 5163),      "qspi": (5164, 5300),       "i2c": (5301, 5393),
        "audio": (5394, 5598),      "clock": (5599, 5788),      "tri": (5789, 5840),
        "vmt": (5841, 5976),        "scu": (5977, 6050),        "pms": (6051, 6371),
        "smm": (6372, 6504),        "vtmon": (6505, 6534),      "scr": (6535, 6912),
        "ir": (6913, 7044),         "wtu": (7045, 7105),        "smu": (7106, 7321),
        "fce": (7322, 7358),        "egtm": (7359, 8377),       "adc": (8378, 8647),
        "debug": (8648, 8669),      "ports": (8670, 8845),      "firmware": (8846, 9147),
    },
}


def open_pdf(chip_or_key):
    """Open PDF by chip name or direct key."""
    import fitz
    path = PDFS.get(chip_or_key)
    if not path or not os.path.exists(path):
        print(f"ERROR: PDF not found for '{chip_or_key}'")
        print(f"Available: {', '.join(PDFS.keys())}")
        sys.exit(1)
    return fitz.open(path)


def get_page_range(chip, chapter, pages_str):
    """Resolve page range from --chapter or --pages argument."""
    if pages_str:
        parts = pages_str.split("-")
        return int(parts[0]), int(parts[1])
    if chapter and chip in CHAPTERS:
        ch = CHAPTERS[chip].get(chapter)
        if ch:
            return ch
        print(f"ERROR: Unknown chapter '{chapter}' for {chip}")
        print(f"Available: {', '.join(CHAPTERS[chip].keys())}")
        sys.exit(1)
    return None, None


def cmd_search(args):
    """Search for keywords within a page range."""
    doc = open_pdf(args.chip)
    start, end = get_page_range(args.chip, args.chapter, args.pages)

    if start is None:
        # Default: search entire document
        start, end = 0, len(doc) - 1
    else:
        # Convert 1-indexed page numbers to 0-indexed
        start -= 1
        end -= 1

    keywords = args.keywords
    max_results = args.max_results
    found = 0

    for page_num in range(start, min(end + 1, len(doc))):
        page = doc[page_num]
        text = page.get_text()

        # All keywords must be present (AND logic)
        if all(kw.lower() in text.lower() for kw in keywords):
            found += 1
            print(f"=== Page {page_num + 1} ===")
            if args.brief:
                # Brief mode: show only lines containing any keyword
                for line in text.split("\n"):
                    if any(kw.lower() in line.lower() for kw in keywords):
                        print(f"  {line.strip()}")
            else:
                # Full mode: show first N chars
                print(text[:args.text_limit])
            print(f"---END--- (page {page_num + 1})")
            print()
            if found >= max_results:
                print(f"[Stopped after {max_results} results. Use --max to show more.]")
                break

    if found == 0:
        print(f"No results found for keywords: {keywords}")
        if start is not None:
            print(f"Search range: pages {start+1}-{end+1}")
    else:
        print(f"\n[Total: {found} pages matched]")
    doc.close()


def cmd_read(args):
    """Read specific pages (full text output)."""
    doc = open_pdf(args.chip)
    start, end = get_page_range(args.chip, args.chapter, args.pages)
    if start is None:
        print("ERROR: --pages or --chapter required for read command")
        sys.exit(1)

    # Convert to 0-indexed
    start -= 1
    end -= 1
    # Limit to 20 pages per read
    if end - start > 19:
        print(f"WARNING: Limiting to 20 pages (requested {end - start + 1})")
        end = start + 19

    for page_num in range(start, min(end + 1, len(doc))):
        page = doc[page_num]
        text = page.get_text()
        print(f"=== Page {page_num + 1} ===")
        print(text)
        print(f"---END--- (page {page_num + 1})")
        print()
    doc.close()


def cmd_chapters(args):
    """List available chapters for a chip."""
    chip = args.chip
    if chip not in CHAPTERS:
        print(f"ERROR: Unknown chip '{chip}'")
        print(f"Available: {', '.join(CHAPTERS.keys())}")
        sys.exit(1)
    print(f"Chapters for {chip}:")
    for name, (start, end) in CHAPTERS[chip].items():
        print(f"  {name:20s}  pages {start}-{end} ({end-start+1} pages)")


def cmd_global(args):
    """Search keyword across ALL PDFs."""
    import fitz
    keyword = args.keyword
    max_per_pdf = args.max_results

    for key, path in PDFS.items():
        if not os.path.exists(path):
            continue
        doc = fitz.open(path)
        found = 0
        for page_num in range(len(doc)):
            page = doc[page_num]
            text = page.get_text()
            if keyword.lower() in text.lower():
                found += 1
                if found <= max_per_pdf:
                    print(f"[{key}] Page {page_num + 1}: ", end="")
                    # Show the line containing the keyword
                    for line in text.split("\n"):
                        if keyword.lower() in line.lower():
                            print(line.strip()[:120])
                            break
        if found > 0:
            if found > max_per_pdf:
                print(f"  ... and {found - max_per_pdf} more matches in {key}")
            print()
        doc.close()


def main():
    parser = argparse.ArgumentParser(description="TC4xx PDF Search Toolkit")
    sub = parser.add_subparsers(dest="command")

    # search
    p_search = sub.add_parser("search", help="Search keywords in page range")
    p_search.add_argument("keywords", nargs="+", help="Keywords (AND logic)")
    p_search.add_argument("--chip", default="tc4dx", choices=list(PDFS.keys()))
    p_search.add_argument("--chapter", help="Chapter name (e.g. egtm, ports)")
    p_search.add_argument("--pages", help="Page range, e.g. 8270-9271")
    p_search.add_argument("--max", dest="max_results", type=int, default=5)
    p_search.add_argument("--brief", action="store_true", help="Show only matching lines")
    p_search.add_argument("--text-limit", type=int, default=3000, help="Max chars per page")

    # read
    p_read = sub.add_parser("read", help="Read specific pages")
    p_read.add_argument("--chip", default="tc4dx", choices=list(PDFS.keys()))
    p_read.add_argument("--chapter", help="Chapter name")
    p_read.add_argument("--pages", help="Page range, e.g. 8440-8445")

    # chapters
    p_ch = sub.add_parser("chapters", help="List chapters for a chip")
    p_ch.add_argument("--chip", default="tc4dx", choices=list(PDFS.keys()))

    # global
    p_global = sub.add_parser("global", help="Search across ALL PDFs")
    p_global.add_argument("keyword", help="Keyword to search")
    p_global.add_argument("--max", dest="max_results", type=int, default=3)

    args = parser.parse_args()
    if args.command == "search":
        cmd_search(args)
    elif args.command == "read":
        cmd_read(args)
    elif args.command == "chapters":
        cmd_chapters(args)
    elif args.command == "global":
        cmd_global(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

```

> (注：内容由 AI 生成，请谨慎参考）
