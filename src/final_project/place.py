"""A listing, its neighborhood, and its recorded sale prices."""

from statistics import fmean


class Place:
    def __init__(self, place_id, host_id, city):
        self.place_id = place_id
        self.host_id = host_id
        self.city = city

    def setup(self):
        """Set the neighbors, quadrant, nightly rate and initial price."""
        size = self.city.size
        x = self.place_id % size
        y = self.place_id // size

        self.neighbours = [
            column + row * size
            for row in range(max(0, y - 1), min(size, y + 2))
            for column in range(max(0, x - 1), min(size, x + 2))
            if (column, row) != (x, y)
        ]
        self.area = int(x >= size / 2) + 2 * int(y >= size / 2)
        self.rate = self.city.rng.randint(*self.city.area_rates[self.area])
        self.price = {0: 900 * self.rate}

    @property
    def latest_price(self):
        """Return the sale price from the most recent recorded month."""
        return self.price[max(self.price)]

    def update_occupancy(self):
        """Draw occupied days using the mean nightly rate in this area."""
        area_average = fmean(
            place.rate for place in self.city.places if place.area == self.area
        )
        minimum, maximum = (5, 15) if self.rate > area_average else (10, 20)
        self.occupancy = self.city.rng.randint(minimum, maximum)
