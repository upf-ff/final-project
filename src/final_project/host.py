"""Monthly rental income and offers made by a host."""


class Host:
    def __init__(self, host_id, place, city, profits=0):
        self.host_id = host_id
        self.city = city
        self.profits = profits
        self.area = place.area
        self.assets = {place.place_id}

    def update_profits(self):
        """Add this month's earnings from the current portfolio."""
        for place_id in self.assets:
            place = self.city.places[place_id]
            self.profits += place.rate * place.occupancy

    def make_bids(self):
        """Offer to buy each affordable property adjacent to the portfolio."""
        neighbors = set()
        for place_id in self.assets:
            neighbors.update(self.city.places[place_id].neighbours)

        bids = []
        for place_id in sorted(neighbors - self.assets):
            place = self.city.places[place_id]
            ask_price = place.latest_price
            spread = self.profits - ask_price
            if spread < 0:
                continue

            # v0: bid_price = self.profits
            # v1: bid_price = ask_price + 0.5 * spread
            bid_price = self.profits
            if self.city.bid_fraction != 1:
                bid_price = ask_price + self.city.bid_fraction * spread

            bids.append({
                "place_id": place_id,
                "seller_id": place.host_id,
                "buyer_id": self.host_id,
                "spread": spread,
                "bid_price": bid_price,
            })
        return bids
