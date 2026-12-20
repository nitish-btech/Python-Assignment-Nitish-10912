# Name: Nitish Kumar
# Roll Number: 10912
# Unit: 5
# Question Number: 5.2

import os
import random

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MARKS_FILE = os.path.join(BASE_DIR, "students_marks.csv")
RESULT_FILE = os.path.join(BASE_DIR, "student_results.csv")

SUBJECTS = [
    "Python",
    "Mathematics",
    "Data Structures",
    "Java",
    "Cyber Security"
]

DPI = 300

COLORS = [
    "#0072B2",
    "#E69F00",
    "#009E73",
    "#CC79A7",
    "#D55E00",
    "#56B4E9"
]

GRADE_ORDER = ["A+", "A", "B", "C", "D", "F"]

GRADE_COLORS = [
    "#009E73",
    "#56B4E9",
    "#0072B2",
    "#E69F00",
    "#D55E00",
    "#999999"
]


def create_sample_data():
    random.seed(10912)
    np.random.seed(10912)

    first = [
        "Aarav", "Diya", "Rohan", "Sneha", "Kabir",
        "Meera", "Vikram", "Anjali", "Imran", "Pooja",
        "Arjun", "Nisha", "Karan", "Riya", "Dev",
        "Isha", "Yash", "Tanvi", "Harsh", "Pari"
    ]

    last = ["Sharma", "Verma"]
    rows = []

    for i in range(40):
        name = f"{first[i % 20]} {last[i // 20]}"

        ability = np.random.normal(68, 14)

        attendance = int(
            np.clip(
                ability + np.random.normal(10, 8),
                50,
                100
            )
        )

        row = {
            "RollNo": 101 + i,
            "Name": name,
            "Attendance": attendance
        }

        for subject in SUBJECTS:
            row[subject] = int(
                np.clip(
                    np.random.normal(ability, 9),
                    20,
                    100
                )
            )

        rows.append(row)

    pd.DataFrame(rows).to_csv(MARKS_FILE, index=False)

    print("Sample file created:", os.path.basename(MARKS_FILE))


def get_grade(percent):
    if percent >= 90:
        return "A+"
    if percent >= 80:
        return "A"
    if percent >= 70:
        return "B"
    if percent >= 60:
        return "C"
    if percent >= 40:
        return "D"

    return "F"


def prepare(df):
    df = df.copy()

    df["Total"] = df[SUBJECTS].sum(axis=1)

    df["Percentage"] = (
        df["Total"] / (len(SUBJECTS) * 100) * 100
    ).round(2)

    df["Grade"] = df["Percentage"].apply(get_grade)

    df["Rank"] = (
        df["Percentage"]
        .rank(ascending=False, method="min")
        .astype(int)
    )

    fails = (df[SUBJECTS] < 40).any(axis=1)

    df["Result"] = np.where(fails, "FAIL", "PASS")

    return df.sort_values("Rank").reset_index(drop=True)


def style_axes(ax, title, xlabel="", ylabel=""):
    ax.set_title(
        title,
        fontsize=13,
        fontweight="bold",
        pad=10
    )

    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)


# Bar Chart

def draw_bar(ax, df):
    averages = df[SUBJECTS].mean().round(2)

    bars = ax.bar(
        SUBJECTS,
        averages.values,
        color=COLORS[0],
        width=0.6
    )

    ax.bar_label(
        bars,
        fmt="%.1f",
        padding=3,
        fontsize=9
    )

    ax.set_ylim(0, 100)
    ax.tick_params(axis="x", rotation=20)

    style_axes(
        ax,
        "Average Marks per Subject",
        "Subject",
        "Average marks"
    )


# Histogram

def draw_histogram(ax, df):
    ax.hist(
        df["Percentage"],
        bins=8,
        color=COLORS[2],
        edgecolor="white"
    )

    mean_value = df["Percentage"].mean()

    ax.axvline(
        mean_value,
        color="#333333",
        linestyle="--",
        linewidth=1.5,
        label=f"Mean {mean_value:.1f}%"
    )

    ax.legend(frameon=False, loc="upper left")

    style_axes(
        ax,
        "Distribution of Percentages",
        "Percentage",
        "Number of students"
    )


# Pie Chart

def draw_pie(ax, df):
    counts = (
        df["Grade"]
        .value_counts()
        .reindex(GRADE_ORDER)
        .fillna(0)
    )

    counts = counts[counts > 0]

    colors = [
        GRADE_COLORS[GRADE_ORDER.index(g)]
        for g in counts.index
    ]

    ax.pie(
        counts.values,
        labels=[
            f"{g} ({int(c)})"
            for g, c in counts.items()
        ],
        colors=colors,
        autopct="%1.0f%%",
        startangle=90,
        wedgeprops={
            "edgecolor": "white",
            "linewidth": 2
        },
        textprops={"fontsize": 9}
    )

    ax.set_title(
        "Grade Distribution",
        fontsize=13,
        fontweight="bold",
        pad=10
    )


# Box Plot

def draw_boxplot(ax, df):
    box = ax.boxplot(
        [df[s] for s in SUBJECTS],
        patch_artist=True,
        tick_labels=SUBJECTS
    )

    for patch in box["boxes"]:
        patch.set_facecolor(COLORS[5])

    for median in box["medians"]:
        median.set_color("#222222")

    ax.tick_params(axis="x", rotation=20)

    style_axes(
        ax,
        "Marks Spread by Subject",
        "Subject",
        "Marks"
    )


# Scatter Plot

def draw_scatter(ax, df):
    ax.scatter(
        df["Attendance"],
        df["Percentage"],
        color=COLORS[4],
        s=40,
        edgecolor="white",
        linewidth=0.8
    )

    slope, intercept = np.polyfit(
        df["Attendance"],
        df["Percentage"],
        1
    )

    x_line = np.linspace(
        df["Attendance"].min(),
        df["Attendance"].max(),
        50
    )

    ax.plot(
        x_line,
        slope * x_line + intercept,
        color="#333333",
        linewidth=2
    )

    correlation = df["Attendance"].corr(
        df["Percentage"]
    )

    ax.text(
        0.04,
        0.9,
        f"Correlation r = {correlation:.2f}",
        transform=ax.transAxes,
        fontsize=10
    )

    style_axes(
        ax,
        "Attendance vs Performance",
        "Attendance (%)",
        "Percentage"
    )

    ax.grid(alpha=0.3)


# Line Chart

def draw_line(ax, df):
    top5 = df.head(5)

    for index, (_, student) in enumerate(top5.iterrows()):
        ax.plot(
            SUBJECTS,
            student[SUBJECTS].astype(float).values,
            marker="o",
            linewidth=2,
            color=COLORS[index],
            label=student["Name"]
        )

    ax.set_ylim(40, 105)
    ax.tick_params(axis="x", rotation=20)

    ax.legend(
        fontsize=8,
        ncol=2,
        frameon=False,
        loc="lower center"
    )

    style_axes(
        ax,
        "Top 5 Students - Subject-wise Marks",
        "Subject",
        "Marks"
    )


CHARTS = [
    ("chart1_average_marks_bar.png", draw_bar),
    ("chart2_percentage_histogram.png", draw_histogram),
    ("chart3_grade_pie.png", draw_pie),
    ("chart4_subject_boxplot.png", draw_boxplot),
    ("chart5_attendance_scatter.png", draw_scatter),
    ("chart6_top5_line.png", draw_line)
]


def save_individual_charts(df):
    for filename, draw in CHARTS:
        fig, ax = plt.subplots(figsize=(8, 5.5))

        draw(ax, df)

        fig.tight_layout()

        path = os.path.join(BASE_DIR, filename)

        fig.savefig(
            path,
            dpi=DPI,
            bbox_inches="tight",
            facecolor="white"
        )

        plt.close(fig)

        print(" saved", filename)


def save_dashboard(df):
    fig, axes = plt.subplots(
        2,
        3,
        figsize=(18, 10)
    )

    for ax, (_, draw) in zip(axes.flatten(), CHARTS):
        draw(ax, df)

    fig.suptitle(
        "Student Performance Dashboard - B.Tech CSE (AIML) Semester 3",
        fontsize=18,
        fontweight="bold"
    )

    fig.tight_layout(rect=[0, 0, 1, 0.96])

    path = os.path.join(
        BASE_DIR,
        "student_performance_dashboard.png"
    )

    fig.savefig(
        path,
        dpi=DPI,
        bbox_inches="tight",
        facecolor="white"
    )

    plt.close(fig)

    print(" saved student_performance_dashboard.png")


def main():
    pd.set_option("display.width", 130)
    pd.set_option("display.max_columns", 20)

    print("=" * 50)
    print(" STUDENT PERFORMANCE REPORT")
    print(" Nitish Kumar | Roll No. 10912")
    print("=" * 50)

    if not os.path.exists(MARKS_FILE):
        create_sample_data()

    try:
        raw = pd.read_csv(MARKS_FILE)

    except (
        FileNotFoundError,
        pd.errors.EmptyDataError
    ) as error:
        print("Could not load marks file:", error)
        return

    missing = [
        column
        for column in SUBJECTS + ["Name", "Attendance"]
        if column not in raw.columns
    ]

    if missing:
        print("Marks file is missing columns:", missing)
        return

    df = prepare(raw)

    df.to_csv(RESULT_FILE, index=False)

    print(
        f"\nStudents: {len(df)}   Result file saved: "
        f"{os.path.basename(RESULT_FILE)}"
    )

    print("\n===== TOP 5 STUDENTS =====")

    print(
        df[
            [
                "Rank",
                "RollNo",
                "Name",
                "Total",
                "Percentage",
                "Grade"
            ]
        ].head().to_string(index=False)
    )

    print("\n===== SUBJECT STATISTICS =====")

    print(
        df[SUBJECTS]
        .describe()
        .loc[["mean", "min", "max", "std"]]
        .round(2)
        .to_string()
    )

    print("\n===== GRADE COUNT =====")

    print(
        df["Grade"]
        .value_counts()
        .reindex(GRADE_ORDER)
        .fillna(0)
        .astype(int)
        .to_string()
    )

    print(
        "\nPass / Fail:",
        df["Result"].value_counts().to_dict()
    )

    print("\nSaving charts (300 DPI):")

    save_individual_charts(df)
    save_dashboard(df)

    print(
        "\nDone! Open the PNG files in the Unit_5 folder."
    )


if __name__ == "__main__":
    main()