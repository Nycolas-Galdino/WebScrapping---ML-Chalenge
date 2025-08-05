from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float
    rating: float
    reviews: int
    url: str
