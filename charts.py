"""One function per chart. Each returns a Matplotlib figure."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

COLOR = "#1f77b4"
sns.set_theme(style="whitegrid", palette="Blues_d")


def _new(title, xlabel="", ylabel=""):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.set(title=title, xlabel=xlabel, ylabel=ylabel)
    return fig, ax


def _done(fig):
    fig.tight_layout()
    return fig


def pie(df):
    counts = df["market_segment"].value_counts()
    top = counts.head(4)
    if len(counts) > 4:
        top.loc["Other segments"] = counts.iloc[4:].sum()
    fig, ax = _new("Bookings by market segment")
    wedges, _, _ = ax.pie(top, autopct="%1.0f%%", colors=sns.color_palette("Blues", len(top)))
    ax.legend(wedges, top.index, loc="center left", bbox_to_anchor=(1, 0.5))
    return _done(fig)


def histogram(df, col):
    fig, ax = _new(f"Distribution of {col}", col, "Bookings")
    sns.histplot(df[col], bins=30, color=COLOR, ax=ax)
    return _done(fig)


def _monthly(df):
    return df.groupby(df["arrival_date"].dt.to_period("M").dt.to_timestamp()).size()


def line(df):
    data = _monthly(df)
    fig, ax = _new("Monthly bookings", "Arrival month", "Bookings")
    ax.plot(data.index, data.values, marker="o", color=COLOR)
    fig.autofmt_xdate()
    return _done(fig)


def bar(df):
    data = df.groupby("hotel")["adr"].mean()
    fig, ax = _new("Average daily rate by hotel", "Hotel", "Average ADR")
    ax.bar(data.index, data.values, color=COLOR)
    return _done(fig)


def scatter(df):
    sample = df.sample(min(len(df), 3000), random_state=1)
    fig, ax = _new("Lead time vs daily rate (sample)", "Lead time (days)", "ADR")
    ax.scatter(sample["lead_time"], sample["adr"], s=8, alpha=0.3, color=COLOR)
    return _done(fig)


def box(df):
    fig, ax = _new("Daily rate by customer type", "Customer type", "ADR")
    sns.boxplot(data=df, x="customer_type", y="adr", color="#8fbbd9", ax=ax)
    return _done(fig)


def heatmap(df):
    corr = df.select_dtypes("number").corr()
    fig, ax = plt.subplots(figsize=(11, 8))
    sns.heatmap(corr, cmap="RdBu_r", center=0, ax=ax)
    ax.set(title="Correlation of numeric features", xlabel="Feature", ylabel="Feature")
    return _done(fig)


def area(df):
    data = _monthly(df).cumsum()
    fig, ax = _new("Cumulative bookings", "Arrival month", "Total bookings")
    ax.fill_between(data.index, data.values, color=COLOR, alpha=0.5)
    fig.autofmt_xdate()
    return _done(fig)


def count(df):
    fig, ax = _new("Meal plan frequency", "Meal plan", "Bookings")
    sns.countplot(data=df, x="meal", color=COLOR, ax=ax)
    return _done(fig)


def violin(df):
    fig, ax = _new("Lead time distribution by hotel", "Hotel", "Lead time (days)")
    sns.violinplot(data=df, x="hotel", y="lead_time", color="#8fbbd9", cut=0, ax=ax)
    return _done(fig)
