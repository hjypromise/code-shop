import os

import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


OUT = r"F:\数据集合\codex\code-shop\Mg4Ta2O9_Nb取代Ta_空气气氛查新表.xlsx"


def style_sheet(ws, widths, row_height=95):
    fill = PatternFill("solid", fgColor="D9EAF7")
    side = Side(style="thin", color="B7B7B7")
    border = Border(left=side, right=side, top=side, bottom=side)
    for row in ws.iter_rows():
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            cell.border = border
            if cell.row == 1:
                cell.font = Font(bold=True)
                cell.fill = fill
    ws.freeze_panes = "A2"
    for i, width in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = width
    for row in range(2, ws.max_row + 1):
        ws.row_dimensions[row].height = row_height


wb = Workbook()

ws = wb.active
ws.title = "查新结论"
ws.append(["方向", "是否已有文献", "代表文献/DOI", "制备方法与气氛", "与课题关系", "发表风险/建议"])
for row in [
    [
        "Mg4Ta2O9 作为热障涂层候选材料",
        "已做过",
        "Sintering, thermal expansion, and thermal transport properties of A4Ta2O9 (A=Ca, Mg) tantalates；10.1016/j.ceramint.2022.04.331",
        "固相混合 + SPS 致密化；论文主要关注致密陶瓷热物性，不是反向共沉淀/Pechini。",
        "证明 Mg4Ta2O9 母体已有 TBC 热导率、热膨胀、硬度、相稳定性数据。",
        "单独做 Mg4Ta2O9 热物性新意不足；必须引入 Nb 取代、空气气氛低温合成、涂层化或 CMAS/热循环等增量。",
    ],
    [
        "A4Ta2O9 的 CMAS 抗腐蚀",
        "已做过",
        "A4Ta2O9 (A=Ca, Mg) tantalate as novel thermal barrier coatings materials with superior CMAS corrosion resistance；10.1016/j.jeurceramsoc.2024.117090",
        "沿用 A4Ta2O9 样品，做 CMAS 接触角、腐蚀和反应产物分析。",
        "说明 Mg4Ta2O9 的 CMAS 方向也有人研究过，但未涉及 Nb 取代 Ta。",
        "若只做 Mg4Ta2O9+CMAS 风险较高；可做 Nb 取代后 CMAS 反应层、热应力和腐蚀深度变化。",
    ],
    [
        "Mg4Ta2-xNbxO9 固溶体系",
        "已做过",
        "Luminescence in the system Mg4Ta2-xNbxO9；10.1016/0022-4596(76)90171-7",
        "早期发光研究；具体陶瓷热障制备路线不是重点。",
        "最关键查新点：Nb 部分取代 Ta 的组成体系不是首次出现。",
        "不能把“首次制备 Mg4Ta2-xNbxO9”作为创新点；应表述为首次系统评价其 TBC 热物性/CMAS/涂层服役性能。",
    ],
    [
        "Mg4(Ta,Nb)2O9 单晶闪烁性能",
        "已做过",
        "Evaluation of scintillation properties of Mg4(Ta,Nb)2O9 single crystals；10.1016/j.jlumin.2022.119614",
        "浮区法制备单晶；非空气粉体路线，非 TBC。",
        "已出现 Mg4Ta1.5Nb0.5O9、Mg4Ta1.0Nb1.0O9 等 Nb 含量。",
        "组成进一步坐实已有；但应用场景完全不同，可用于说明你的 TBC 方向仍有空白。",
    ],
    [
        "Mg4TaNbO9 荧光粉",
        "已做过，且很新",
        "Ultrabroadband near-infrared Cr3+-doped Mg4TaNbO9 phosphor；10.1016/j.jssc.2025.125555",
        "高温固相法；以 MgO、Ta2O5、Nb2O5、Cr2O3 为原料；非 TBC。",
        "Mg4TaNbO9 即 x=1 的等量 Ta/Nb 已有结构精修和发光性能。",
        "避免只选 x=1 做结构/相纯度；建议设计 x=0.1-0.5 或梯度固溶并围绕热导降低机制展开。",
    ],
    [
        "Mg4(Nb,Ta,Sb)2O9 微波介电陶瓷",
        "已做过",
        "Compositional effects of Nb site on microwave dielectric properties of Mg4(Nb,Ta,Sb)2O9 ceramics；10.1007/s43207-021-00133-5",
        "固相反应，1400 C/5 h 烧结；非 TBC。",
        "说明 Nb/Ta/Sb 在刚玉结构 B 位调控已有介电研究。",
        "可作为 B 位固溶可行性证据；但不能作为 TBC 创新点。",
    ],
    [
        "Mg4Ta2O9 化学法粉体：共沉淀",
        "已有，可参考",
        "A co-precipitation technique to prepare BiNbO4, MgTiO3 and Mg4Ta2O9 powders；10.1016/j.materresbull.2005.08.010",
        "NaOH 或 NH4OH/(NH4)2CO3 共沉淀，前驱体 750 C 热处理；可按空气气氛设计。",
        "接近你偏好的共沉淀路线，但文中是普通共沉淀，不是严格反向共沉淀，也未做 Nb 取代/TBC。",
        "适合作为粉体合成方法基础；你的创新可以是反向共沉淀制备 Mg4Ta2-xNbxO9 并评价 TBC 性能。",
    ],
    [
        "Mg4Ta2O9 化学法粉体：柠檬酸凝胶/类 Pechini",
        "已有，可参考",
        "Preparation of fine MgTa2O6 and Mg4Ta2O9 powders by chemical methods；10.1016/j.mseb.2005.02.058",
        "Mg(NO3)2、TaF5、柠檬酸水溶液加热成胶，750 C 分解得到 Mg4Ta2O9；未强调氧气气氛，可按空气煅烧路线借鉴。",
        "符合你偏好的 Pechini/柠檬酸思路，但不是 Nb 取代，也不是 TBC。",
        "可作为空气中 Pechini 前驱体路线参考；需要补充 Nb 源和空气煅烧窗口。",
    ],
    [
        "Mg4Ta2O9 水系溶胶-凝胶纳米粉",
        "有，但不符合你的气氛要求",
        "Study on synthesis and evolution of nanocrystalline Mg4Ta2O9 by aqueous sol-gel process；10.1142/S0218625X12500242",
        "原文明确为氧气气氛 600-800 C 结晶。",
        "不建议作为你的工艺依据，因为你明确要求空气气氛。",
        "从候选工艺表中剔除；最多在综述中一句带过“氧气气氛路线已有”。",
    ],
]:
    ws.append(row)

ws2 = wb.create_sheet("推荐文献表")
ws2.append(["参考文献", "材料体系", "制备方法", "制备步骤", "性能/结果", "doi"])
for row in [
    [
        "A co-precipitation technique to prepare BiNbO4, MgTiO3 and Mg4Ta2O9 powders",
        "Mg4Ta2O9；同时涉及 BiNbO4、MgTiO3",
        "共沉淀法；可改造成反向共沉淀；空气热处理优先设计",
        "金属阳离子在碱性条件下同步沉淀为氢氧化物/碳酸盐；沉淀剂为 NaOH 或 NH4OH/(NH4)2CO3；沉淀前驱体洗涤、干燥后 750 C 热处理得到 Mg4Ta2O9 粉体。",
        "得到纯相、超细 Mg4Ta2O9 粉体。适合作为你做 Mg4Ta2-xNbxO9 反向共沉淀的路线参考，但需要加入 Nb 源并重新优化 pH、沉淀顺序和煅烧温度。",
        "https://doi.org/10.1016/j.materresbull.2005.08.010",
    ],
    [
        "Preparation of fine MgTa2O6 and Mg4Ta2O9 powders by chemical methods",
        "MgTa2O6；Mg4Ta2O9",
        "柠檬酸凝胶/类 Pechini；空气煅烧路线可借鉴",
        "Mg(NO3)2、TaF5 与柠檬酸配成水溶液，水浴加热形成凝胶；凝胶 750 C 分解得到 Mg4Ta2O9 细晶粉体。",
        "低温得到 Mg4Ta2O9 细晶粉体。适合作为空气气氛 Pechini 路线基础；但未研究 Nb 部分取代 Ta，也未测热障涂层性能。",
        "https://doi.org/10.1016/j.mseb.2005.02.058",
    ],
    [
        "Sintering, thermal expansion, and thermal transport properties of A4Ta2O9 (A=Ca, Mg) tantalates",
        "Mg4Ta2O9；Ca4Ta2O9",
        "固相混合 + SPS 烧结；次选，但直接 TBC",
        "AO 与 Ta2O5 干燥除湿后按化学计量比称量；乙醇球磨、干燥、过筛、压片；通过高温收缩/接触角测试确定致密化，SPS 获得致密陶瓷。",
        "直接证明 Mg4Ta2O9 具有 TBC 候选热物性：低热导、高热膨胀、相稳定和一定力学性能。你需要避免重复母体工作，重点做 Nb 取代后的变化机制。",
        "https://doi.org/10.1016/j.ceramint.2022.04.331",
    ],
    [
        "A4Ta2O9 (A=Ca, Mg) tantalate as novel thermal barrier coatings materials with superior CMAS corrosion resistance",
        "Mg4Ta2O9；Ca4Ta2O9；CMAS",
        "固相/SPS 样品 + CMAS 腐蚀；次选，但直接 TBC 服役环境",
        "制备 CMAS 粉末后进行接触角、粉末覆盖腐蚀、混粉反应等实验，分析反应产物和腐蚀深度。",
        "Mg4Ta2O9 已被用于 CMAS 抗腐蚀评价。你的 Nb 取代课题可切入 Nb 对 CMAS 反应产物、反应层致密性和界面热应力的影响。",
        "https://doi.org/10.1016/j.jeurceramsoc.2024.117090",
    ],
    [
        "Luminescence in the system Mg4Ta2-xNbxO9",
        "Mg4Ta2-xNbxO9",
        "制备路线非 TBC 重点；用于查新",
        "系统研究 Mg4Ta2-xNbxO9 的发光激发、发射和衰减行为。",
        "证明 Nb 部分取代 Ta 的 Mg4Ta2-xNbxO9 体系早已存在；但不是热障涂层性能方向。",
        "https://doi.org/10.1016/0022-4596(76)90171-7",
    ],
    [
        "Evaluation of scintillation properties of Mg4(Ta,Nb)2O9 single crystals",
        "Mg4Ta2O9、Mg4Ta1.5Nb0.5O9、Mg4Ta1.0Nb1.0O9、Mg4Nb2O9 等",
        "浮区法单晶；非空气粉体路线",
        "采用浮区法制备 Mg4(Ta,Nb)2O9 单晶，测试光致发光、闪烁和剂量性能。",
        "进一步证明 Mg4(Ta,Nb)2O9 具体成分已被制备和评价；但没有热导率、热膨胀、CMAS 或涂层热循环。",
        "https://doi.org/10.1016/j.jlumin.2022.119614",
    ],
    [
        "Ultrabroadband near-infrared Cr3+-doped Mg4TaNbO9 phosphor synthesized by a solid-state route for near-infrared LED applications",
        "Mg4TaNbO9:Cr3+",
        "高温固相法；非 TBC",
        "MgO、Ta2O5、Nb2O5、Cr2O3 按化学计量比混合，经高温固相反应得到 Mg4TaNbO9:Cr3+ 荧光粉。",
        "Mg4TaNbO9 这个 x=1 组成已有 2025 年新文献，且做了结构精修和发光性能；你的热障方向仍可做，但 x=1 不能作为组成首创。",
        "https://doi.org/10.1016/j.jssc.2025.125555",
    ],
    [
        "Compositional effects of Nb site on microwave dielectric properties of Mg4(Nb,Ta,Sb)2O9 ceramics",
        "Mg4(Nb,Ta,Sb)2O9",
        "固相反应；非 TBC",
        "研究 Nb 位 Ta、Sb 等五价离子替代对刚玉结构、键价、八面体畸变和微波介电性能的影响。",
        "可证明 Ta/Nb/Sb 在 Mg4Nb2O9 基刚玉结构 B 位调控可行；不是热障涂层。",
        "https://doi.org/10.1007/s43207-021-00133-5",
    ],
]:
    ws2.append(row)

ws3 = wb.create_sheet("建议实验设计")
ws3.append(["模块", "建议"])
for row in [
    ["组成", "建议从 Mg4Ta2-xNbxO9 入手，x=0、0.1、0.2、0.3、0.5；谨慎把 x=1 作为核心，因为 Mg4TaNbO9 已有新文献。"],
    ["制备", "优先设计空气气氛反向共沉淀和空气气氛 Pechini/柠檬酸凝胶两条路线；避免引用或采用明确氧气气氛的 2012 水系溶胶-凝胶路线作为主工艺。"],
    ["关键表征", "XRD/Rietveld 确认 Nb 进入 Ta 位和晶格参数变化；SEM/EDS 看均匀性；Raman/XPS 可辅助讨论局域结构和键合。"],
    ["TBC 性能", "热导率 100-1000 C、热膨胀至 1200 C、硬度/模量/断裂韧性、相稳定、烧结抗力。"],
    ["服役性能", "建议加入 CMAS 腐蚀和热循环/水淬热震；这是区别于发光、介电文献的关键。"],
    ["创新表述", "不要写“首次合成 Mg4Ta2-xNbxO9”；建议写“首次将 Nb 部分取代的 Mg4Ta2O9 刚玉型陶瓷作为 TBC 候选材料进行热物性与 CMAS/热循环服役评价”。"],
]:
    ws3.append(row)

style_sheet(ws, [28, 20, 48, 40, 48, 52])
style_sheet(ws2, [50, 30, 32, 62, 62, 45])
style_sheet(ws3, [18, 90], row_height=70)

green = PatternFill("solid", fgColor="E2F0D9")
warn = PatternFill("solid", fgColor="FCE4D6")
for row in range(2, ws.max_row + 1):
    value = ws.cell(row, 6).value or ""
    if "风险较高" in value or "不能" in value:
        ws.cell(row, 6).fill = warn
    elif "建议" in value or "适合" in value:
        ws.cell(row, 6).fill = green
for row in range(2, ws2.max_row + 1):
    cell = ws2.cell(row=row, column=6)
    cell.hyperlink = cell.value
    cell.style = "Hyperlink"

wb.save(OUT)
print(OUT)
print(os.path.getsize(OUT))
