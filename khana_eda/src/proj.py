import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

import os

def save_chart(filename):
    if not os.path.exists(filename):
        plt.savefig(filename)
        print(f"Saved: {filename}")
    else:
        print(f"{filename} already exists. Not saved again.")
df = pd.read_csv("data/data.csv")
sns.set_theme(style="whitegrid")
def bar():
    plt.figure(figsize=(7,6))
    sns.countplot(
        data=df,
        x="Course",
        hue="Result",
        palette="Set2"
    )
    plt.title("Students Count")
    plt.xlabel("Course")
    plt.ylabel("Number of Students")
    plt.savefig("chart/bar_chart.png")
    plt.show()

def hist():
    plt.figure(figsize=(6,4))
    sns.histplot(
        data=df,
        x="FinalMarks",
        bins=10,
        color="red",
    )
    plt.title("Distribution of Final Marks")
    plt.xlabel("Final Marks")
    plt.ylabel("Number of Students")
    plt.savefig("chart/hist_chart.png")
    plt.show()

def scatter():
    plt.figure(figsize=(6,5))
    sns.scatterplot(
        data=df,
        x="Course",
        y="FinalMarks",
        hue="Result",
        palette="Set1",
    )
    plt.title("Course vs Final Marks")
    plt.xlabel("Course")
    plt.ylabel("Final Marks")
    plt.savefig("chart/scatter_chart.png")
    plt.show()

while True:
    print("\n===== STUDENT EDA MENU =====")
    print("1. Bar Chart")
    print("2. Histogram")
    print("3. Scatter Plot")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")
    if choice == "1":
        bar()
    elif choice == "2":
        hist()
    elif choice == "3":
        scatter()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")