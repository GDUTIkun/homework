import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter


ROOT = Path(__file__).resolve().parent
MAIN = "#244E70"
SUPPORT = "#5889B0"
SECONDARY = "#94B9D5"
ACCENT = "#C17C41"


def read_counts(source):
    sections = re.split(r"^\*\*(\d+)\. ", source.read_text(encoding="utf-8"), flags=re.M)
    questions = {}
    for number, section in zip(sections[1::2], sections[2::2], strict=True):
        options = re.findall(r"^- ([A-Z]) [^：\n]+：(\d+)[ \t]*$", section, flags=re.M)
        questions[int(number)] = {option: int(count) for option, count in options}
    return questions


def draw_chart(output, number, title, rows, sample_size):
    labels, counts, colors = zip(*rows, strict=True)
    if sample_size <= 0 or any(count > sample_size for count in counts):
        raise ValueError(f"图 3-{number} 的频数或样本量有误")
    rates = [100 * count / sample_size for count in counts]

    fig, ax = plt.subplots(figsize=(7.2, 2.6))
    fig.subplots_adjust(left=0.38, right=0.93, top=0.94, bottom=0.15)

    bars = ax.barh(labels, rates, color=colors, height=0.56)
    ax.bar_label(bars, fmt="%.1f%%", padding=5, color=MAIN, fontsize=10)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xticks(range(0, 101, 20))
    ax.xaxis.set_major_formatter(PercentFormatter(xmax=100, decimals=0))
    ax.tick_params(axis="y", length=0, pad=9, labelsize=10, labelcolor=MAIN)
    ax.tick_params(axis="x", length=0, pad=5, labelsize=9, labelcolor=MAIN)
    ax.set_axisbelow(True)
    ax.grid(axis="x", color=SECONDARY, alpha=0.3, linewidth=0.7)
    ax.spines[:].set_visible(False)

    fig.savefig(output, metadata={"Title": f"图 3-{number} {title}"})
    plt.close(fig)


def main():
    plt.rcParams.update({"font.family": ["WenQuanYi Micro Hei", "DejaVu Sans"], "pdf.fonttype": 42})
    questions = read_counts(ROOT / "问卷" / "结果.md")
    recognition, activity, intention = (questions[number] for number in (3, 4, 5))
    barriers, measures = questions[6], questions[8]
    sample_size = sum(recognition.values())
    if sum(intention.values()) != sample_size:
        raise ValueError("第 3 题和第 5 题的单选合计不一致")

    charts = [
        (
            "大学生非遗文化认同与参与现状对比",
            [
                ("认同非遗文化价值", recognition["A"] + recognition["B"], MAIN),
                ("观看非遗相关视频", activity["A"], MAIN),
                ("愿意长期学习或参与传承", intention["A"] + intention["B"], MAIN),
                ("点赞、转发或主动宣传", activity["B"], SUPPORT),
                ("参加线下体验活动", activity["D"], SUPPORT),
                ("短期学习非遗技艺", activity["E"], SECONDARY),
                ("长期学习或参与传承", activity["F"], ACCENT),
            ],
        ),
        (
            "青年参与非遗传承的现实障碍",
            [
                ("学业、工作压力大，缺少时间", barriers["A"], ACCENT),
                ("缺乏学习渠道和实践机会", barriers["C"], MAIN),
                ("经济回报有限、前景不明", barriers["D"], MAIN),
                ("学习难度大、周期长", barriers["B"], MAIN),
                ("与现代生活联系较少", barriers["E"], MAIN),
                ("缺乏兴趣", barriers["F"], MAIN),
                ("其他", barriers["G"], SECONDARY),
            ],
        ),
        (
            "青年非遗传承的实践路径",
            [
                ("推动非遗与现代生活、文创结合", measures["C"], ACCENT),
                ("高校开设课程及实践活动", measures["A"], MAIN),
                ("利用数字技术传播非遗", measures["B"], MAIN),
                ("增加体验和技艺学习机会", measures["D"], MAIN),
                ("改善传承人待遇与职业发展", measures["E"], MAIN),
                ("鼓励青年结合专业创新", measures["F"], MAIN),
                ("其他", measures["G"], SECONDARY),
            ],
        ),
    ]

    figures = ROOT / "figures"
    figures.mkdir(exist_ok=True)
    for number, (title, rows) in enumerate(charts, start=1):
        draw_chart(figures / f"fig3-{number}.pdf", number, title, rows, sample_size)


if __name__ == "__main__":
    main()
