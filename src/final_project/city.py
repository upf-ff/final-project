"""Grid initialization and monthly clearing of the property market."""

from random import Random

import pandas as pd

from final_project.host import Host
from final_project.place import Place


class City:
    def __init__(self, size, area_rates, *, seed=None, bid_fraction=1):
        self.size = size
        self.area_rates = area_rates
        self.step = 0
        self.rng = Random(seed)
        self.bid_fraction = bid_fraction

    def initialize(self):
        """Set up all places before initializing their original hosts."""
        self.places = [
            Place(place_id, place_id, self)
            for place_id in range(self.size ** 2)
        ]
        for place in self.places:
            place.setup()
        self.hosts = [Host(place.host_id, place, self) for place in self.places]

    def approve_bids(self, bids):
        """Approve at most one bid per buyer and at most one per property."""
        if not bids:
            return []

        ordered_bids = pd.DataFrame(bids).sort_values(
            "spread", ascending=False, kind="stable"
        )
        approved = []
        used_buyers = set()
        used_places = set()
        for bid in ordered_bids.to_dict("records"):
            buyer_id = bid["buyer_id"]
            place_id = bid["place_id"]
            if buyer_id in used_buyers or place_id in used_places:
                continue

            approved.append(bid)
            used_buyers.add(buyer_id)
            used_places.add(place_id)

        return approved

    def execute_transactions(self, transactions):
        """Settle all approved sales and update the ownership records."""
        for transaction in transactions:
            buyer = self.hosts[transaction["buyer_id"]]
            seller = self.hosts[transaction["seller_id"]]
            place = self.places[transaction["place_id"]]
            price = transaction["bid_price"]

            buyer.profits -= price
            seller.profits += price
            buyer.assets.add(place.place_id)
            seller.assets.remove(place.place_id)
            place.host_id = buyer.host_id
            place.price[self.step] = price

    def clear_market(self):
        """Collect, approve and settle this month's bids."""
        bids = [bid for host in self.hosts for bid in host.make_bids()]
        transactions = self.approve_bids(bids)
        if transactions:
            self.execute_transactions(transactions)
        return transactions

    def iterate(self):
        """Advance one month and return the transactions for that month."""
        self.step += 1
        for place in self.places:
            place.update_occupancy()
        for host in self.hosts:
            host.update_profits()
        return self.clear_market()
