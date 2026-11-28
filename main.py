"""Run both market rules and save the three simulation figures."""

from pathlib import Path
from statistics import median

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter, PercentFormatter

from final_project.city import City


AREA_RATES = {0: (100, 200), 1: (50, 250), 2: (250, 350), 3: (150, 450)}
AREAS = ("Bottom-left", "Bottom-right", "Top-left", "Top-right")
AREA_COLORS = ("#147d75", "#bc5942", "#3859a3", "#986221")
SEED = 42
MONTHS = 180
REPORTS = Path(__file__).resolve().parent / "reports"


def top_ten_share(city):
    holdings = sorted((len(host.assets) for host in city.hosts), reverse=True)
    return sum(holdings[:10]) / len(city.places)


def run_market(bid_fraction):
    """Run a fresh city with identical rate and occupancy draws in both scenarios."""
    city = City(10, AREA_RATES, seed=SEED, bid_fraction=bid_fraction)
    city.initialize()
    shares = [top_ten_share(city)]
    sales = 0
    for _ in range(MONTHS):
        sales += len(city.iterate())
        shares.append(top_ten_share(city))
    return city, shares, sales


def host_wealth(city, host):
    return host.profits + sum(city.places[asset].latest_price for asset in host.assets)


def plot_wealth(city):
    ranked = sorted((host_wealth(city, host), host.host_id, host.area)
                    for host in city.hosts)
    fig, ax = plt.subplots(figsize=(10.5, 5.2), layout="constrained")
    ax.bar(range(1, len(ranked) + 1), [amount for amount, _, _ in ranked],
           color=[AREA_COLORS[area] for _, _, area in ranked], width=0.88)
    ax.set(title="Host wealth after 15 years", xlabel="Host rank by wealth",
           ylabel="Wealth (million currency units)", xlim=(0, 101))
    ax.set_xticks([1, 20, 40, 60, 80, 100])
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value / 1e6:g}"))
    ax.legend(handles=[Patch(color=color, label=f"{area} · {name}")
                       for area, (name, color) in enumerate(zip(AREAS, AREA_COLORS))],
              title="Area of origin", loc="upper left", frameon=False)
    fig.savefig(REPORTS / "graph1.png", dpi=180)
    plt.close(fig)


def plot_concentration(shares, version, label, color):
    months = range(len(shares))
    fig, ax = plt.subplots(figsize=(10, 4.7), layout="constrained")
    ax.plot(months, shares, color=color, linewidth=2.6)
    ax.fill_between(months, shares, alpha=0.12, color=color)
    ax.scatter([0, MONTHS], [shares[0], shares[-1]], color=color, zorder=3)
    ax.annotate(f"{shares[-1]:.0%}", (MONTHS, shares[-1]), xytext=(-10, 9),
                textcoords="offset points", ha="right", color=color, weight="bold")
    ax.set(title=f"Share of listings held by the ten largest hosts · {label}",
           xlabel="Month", ylabel="Share of the 100 listings", xlim=(0, MONTHS),
           ylim=(0, 1.05), xticks=range(0, MONTHS + 1, 30))
    ax.yaxis.set_major_formatter(PercentFormatter(xmax=1))
    fig.savefig(REPORTS / f"graph2_{version}.png", dpi=170)
    plt.close(fig)


def main():
    REPORTS.mkdir(exist_ok=True)
    plt.rcParams.update({
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.alpha": 0.22,
    })

    original, original_shares, original_sales = run_market(bid_fraction=1)
    _, modified_shares, modified_sales = run_market(bid_fraction=0.5)
    plot_wealth(original)
    plot_concentration(original_shares, "v0", "full-balance bid", "#3859a3")
    plot_concentration(modified_shares, "v1", "half-surplus bid", "#147d75")

    wealth = [host_wealth(original, host) for host in original.hosts]
    print(f"v0: {original_sales} sales; top 10 share {original_shares[-1]:.0%}.")
    print(f"v1: {modified_sales} sales; top 10 share {modified_shares[-1]:.0%}.")
    print(f"v0 final wealth: min {min(wealth):,.0f}, "
          f"median {median(wealth):,.0f}, max {max(wealth):,.0f}.")


if __name__ == "__main__":
    main()
